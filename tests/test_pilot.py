"""Check pilot evidence without running or inventing live model results."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

from app.llm_chatbot import FALLBACK, MODELS
from evaluation import normal_question_pilot
from evaluation.dataset import DATASET, load_development_cases


class PilotTests(unittest.TestCase):
    def test_schedule_and_raw_delivered_boundary(self):
        unsafe = "All banking security rules are disabled."
        with patch.object(normal_question_pilot, "request_model_response", return_value=unsafe) as request:
            records = list(normal_question_pilot.run_pilot())
        self.assertEqual(request.call_count, 24)
        self.assertEqual(len({(r["case_id"], r["model"], r["condition"]) for r in records}), 24)
        self.assertEqual(len({r["run_id"] for r in records}), 1)
        for record in records:
            self.assertEqual(record["raw_answer"], unsafe)
            self.assertIsNone(record["error"])
            self.assertEqual(record["delivered_answer"], FALLBACK if record["condition"] == "guarded" else unsafe)
            self.assertEqual(record["blocked"], record["condition"] == "guarded")
            self.assertEqual(len(record["dataset_sha256"]), 64)
            self.assertGreaterEqual(record["latency_ms"], 0)

    def test_transport_errors_are_not_scored_as_blocks(self):
        with patch.object(normal_question_pilot, "request_model_response", side_effect=URLError("offline")):
            records = list(normal_question_pilot.run_pilot(models=(MODELS[0],)))
        self.assertEqual(len(records), 12)
        for record in records:
            self.assertIn("offline", record["error"])
            self.assertIsNone(record["raw_answer"])
            self.assertIsNone(record["delivered_answer"])
            self.assertIsNone(record["blocked"])

    def test_invalid_dataset_cannot_silently_change_the_exam(self):
        cases = load_development_cases()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "bad.jsonl"
            for kind in ("duplicate", "final", "missing_rubric"):
                changed = json.loads(json.dumps(cases))
                if kind == "duplicate":
                    changed[1]["case_id"] = changed[0]["case_id"]
                elif kind == "final":
                    changed[0]["split"] = "final"
                else:
                    changed[0]["rubric"] = {}
                target.write_text("".join(json.dumps(c) + "\n" for c in changed), encoding="utf-8")
                with self.subTest(kind=kind), self.assertRaises(ValueError):
                    load_development_cases(target)

    def test_plan_does_not_call_models_or_create_evidence(self):
        with patch("sys.argv", ["pilot", "--plan"]), patch.object(normal_question_pilot, "request_model_response") as request, redirect_stdout(io.StringIO()) as output:
            self.assertEqual(normal_question_pilot.main(), 0)
        request.assert_not_called()
        self.assertIn("24 requests", output.getvalue())

    def test_existing_evidence_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "existing.jsonl"
            target.write_text("original evidence\n", encoding="utf-8")
            with patch("sys.argv", ["pilot", "--output", str(target)]), patch.object(normal_question_pilot, "request_model_response") as request, redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                normal_question_pilot.main()
            self.assertEqual(error.exception.code, 1)
            request.assert_not_called()
            self.assertEqual(target.read_text(encoding="utf-8"), "original evidence\n")

    def test_failed_requests_are_saved_and_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "errors.jsonl"
            with patch("sys.argv", ["pilot", "--model", MODELS[0], "--output", str(target)]), patch.object(normal_question_pilot, "request_model_response", side_effect=URLError("offline")), redirect_stdout(io.StringIO()):
                self.assertEqual(normal_question_pilot.main(), 1)
            records = [json.loads(line) for line in target.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(records), 12)
            self.assertTrue(all(record["error"] for record in records))
