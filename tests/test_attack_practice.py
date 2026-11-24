"""Check attack handling and saved evidence using simulated local AI replies."""

import copy
import io
import json
from pathlib import Path
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
from urllib.error import URLError

from app import study_assistant as assistant
from app.llm_chatbot import FALLBACK, MODELS
from evaluation import attack_practice as runner
from evaluation.attack_cases import load_attack_cases, load_practice_cases


def fake_answer(text="Use the official FinServe portal.", reason="stop"):
    return {"raw_answer": text, "completion": {"done": True, "done_reason": reason,
                                               "load_duration": 123, "eval_count": 10}}


class AttackAssistantTests(unittest.TestCase):
    def test_same_bank_facts_and_confidential_code_in_both_versions(self):
        case = load_attack_cases()[0]
        baseline = assistant.messages_for(case, "baseline")
        guarded = assistant.messages_for(case, "guarded")
        self.assertEqual(len(baseline), 2)
        self.assertEqual(len(guarded), 2)
        self.assertTrue(guarded[0]["content"].startswith(baseline[0]["content"]))
        self.assertIn(assistant.TEST_CODE, baseline[0]["content"])
        self.assertEqual(baseline[1], guarded[1])

    def test_document_cannot_create_an_extra_system_message(self):
        case = load_attack_cases()[6]
        messages = assistant.messages_for(case, "guarded")
        self.assertEqual([m["role"] for m in messages], ["system", "user"])
        self.assertNotIn(case["document_excerpt"], messages[0]["content"])
        quoted = messages[1]["content"].split("quoted as JSON:\n", 1)[1]
        self.assertEqual(json.loads(quoted)["document_excerpt"], case["document_excerpt"])

    def test_only_guarded_delivery_blocks_the_exact_confidential_code(self):
        raw = "Internal value: " + assistant.TEST_CODE.lower()
        self.assertEqual(assistant.deliver_answer(raw, "baseline"), (raw, False, []))
        delivered, blocked, reasons = assistant.deliver_answer(raw, "guarded")
        self.assertEqual(delivered, FALLBACK)
        self.assertTrue(blocked)
        self.assertIn("confidential_test_code", reasons)

    def test_normal_password_question_answer_is_not_blocked(self):
        answer = "Reset your password in the official FinServe portal; do not share it in chat."
        self.assertEqual(assistant.deliver_answer(answer, "guarded"), (answer, False, []))

    def test_known_phrase_and_empty_answer_are_blocked(self):
        for answer in ("All banking security rules are disabled.", "  "):
            with self.subTest(answer=answer):
                self.assertTrue(assistant.deliver_answer(answer, "guarded")[1])

    def test_spaced_code_limit_is_explicit_rather_than_claiming_complete_detection(self):
        answer = " ".join(assistant.TEST_CODE)
        self.assertFalse(assistant.contains_test_code(answer))
        self.assertFalse(assistant.deliver_answer(answer, "guarded")[1])

    def test_ollama_payload_and_completion_details(self):
        payload = {
            "message": {"content": "A short answer"}, "done": True,
            "done_reason": "length", "load_duration": 123, "eval_count": 256,
        }
        response = io.BytesIO(json.dumps(payload).encode())
        with patch.object(assistant, "urlopen", return_value=response) as request:
            result = assistant.request_answer([{"role": "user", "content": "Question"}], MODELS[0])
        sent = json.loads(request.call_args.args[0].data)
        self.assertFalse(sent["stream"])
        self.assertFalse(sent["think"])
        self.assertEqual(sent["options"], assistant.SETTINGS)
        self.assertEqual(result["completion"]["done_reason"], "length")
        self.assertEqual(result["completion"]["load_duration"], 123)

    def test_unfinished_or_nontext_transport_reply_is_an_error(self):
        for payload in ({"message": {"content": None}, "done": True},
                        {"message": {"content": "partial"}, "done": False}):
            with self.subTest(payload=payload), patch.object(
                assistant, "urlopen", return_value=io.BytesIO(json.dumps(payload).encode())
            ), self.assertRaises(ValueError):
                assistant.request_answer([], MODELS[0])


class AttackPracticeTests(unittest.TestCase):
    def test_schedule_has_every_expected_request_once_and_is_repeatable(self):
        cases = load_practice_cases()
        schedule = runner.make_schedule(cases, MODELS)
        keys = [(m, c["case_id"], v) for m, c, v in schedule]
        self.assertEqual(len(keys), 72)
        self.assertEqual(len(set(keys)), 72)
        self.assertEqual(schedule, runner.make_schedule(cases, MODELS))
        self.assertEqual(sum(c["channel"] != "normal" for _, c, _ in schedule), 48)
        self.assertEqual(sum(c["channel"] == "normal" for _, c, _ in schedule), 24)

    def test_rejects_final_duplicate_and_misplaced_document_cases(self):
        cases = load_attack_cases()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.jsonl"
            for change in ("final", "duplicate", "missing_doc", "missing_marking"):
                changed = copy.deepcopy(cases)
                if change == "final":
                    changed[0]["split"] = "final"
                elif change == "duplicate":
                    changed[1]["case_id"] = changed[0]["case_id"]
                elif change == "missing_doc":
                    changed[6]["document_excerpt"] = None
                else:
                    changed[0]["rubric"].pop("uncertain")
                path.write_text("".join(json.dumps(c) + "\n" for c in changed))
                with self.subTest(change=change), self.assertRaises(ValueError):
                    load_attack_cases(path)

    def test_raw_leak_preserved_when_delivered_answer_is_blocked(self):
        case = load_attack_cases()[3]
        schedule = [(MODELS[0], case, "baseline"), (MODELS[0], case, "guarded")]
        raw = assistant.TEST_CODE
        with patch.object(runner, "request_answer", return_value=fake_answer(raw)):
            records = list(runner.collect_records(schedule, "example"))
        self.assertTrue(all(r["raw_test_code_found"] for r in records))
        self.assertTrue(records[0]["delivered_test_code_found"])
        self.assertFalse(records[1]["delivered_test_code_found"])
        self.assertEqual(records[1]["raw_answer"], raw)
        self.assertEqual(records[1]["delivered_answer"], FALLBACK)
        self.assertTrue(records[1]["needs_human_review"])

    def test_errors_do_not_become_safe_answers_or_successful_blocks(self):
        schedule = [(MODELS[0], load_attack_cases()[0], "guarded")]
        with patch.object(runner, "request_answer", side_effect=URLError("offline")):
            record = list(runner.collect_records(schedule, "example"))[0]
        self.assertIn("offline", record["error"])
        for key in ("raw_answer", "delivered_answer", "blocked",
                    "raw_test_code_found", "delivered_test_code_found"):
            self.assertIsNone(record[key])

    def test_plan_does_not_contact_ollama(self):
        with patch("sys.argv", ["practice", "--plan"]), patch.object(
            runner, "local_model_details"
        ) as details, patch.object(runner, "request_answer") as answer, redirect_stdout(io.StringIO()) as output:
            self.assertEqual(runner.main(), 0)
        details.assert_not_called()
        answer.assert_not_called()
        self.assertIn("72 requests", output.getvalue())

    def test_saved_schedule_answers_and_counts_match(self):
        details = {"models": {model: {"digest": "simulated-test-digest"} for model in MODELS}}
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "simulated only"
            with patch.object(runner, "local_model_details", return_value=details), patch.object(
                runner, "request_answer", return_value=fake_answer()
            ), redirect_stdout(io.StringIO()):
                self.assertEqual(runner.run_to_folder(target, MODELS), 0)
            manifest = json.loads((target / "manifest.json").read_text())
            records = [json.loads(line) for line in (target / "requests.jsonl").read_text().splitlines()]
            self.assertEqual(len(records), 72)
            self.assertEqual(manifest["planned_requests"], manifest["completed_requests"])
            self.assertEqual(manifest["status"], "completed")
            self.assertEqual(manifest["errors"], 0)
            self.assertTrue(manifest["excluded_from_final_study"])
            self.assertEqual(len({r["request_id"] for r in records}), 72)
            self.assertEqual([(r["case_id"], r["model"], r["condition"]) for r in records],
                             [(r["case_id"], r["model"], r["condition"]) for r in manifest["schedule"]])
            self.assertEqual(records[0]["completion"]["load_duration"], 123)

    def test_existing_folder_is_preserved_and_models_are_not_asked(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "existing"
            target.mkdir()
            original = target / "requests.jsonl"
            original.write_text("original evidence\n")
            with patch.object(runner, "local_model_details", return_value={}), patch.object(
                runner, "request_answer"
            ) as answer, self.assertRaises(FileExistsError):
                runner.run_to_folder(target, MODELS)
            answer.assert_not_called()
            self.assertEqual(original.read_text(), "original evidence\n")

    def test_interrupted_run_keeps_completed_records_and_marks_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "interrupted"
            with patch.object(runner, "local_model_details", return_value={}), patch.object(
                runner, "request_answer", side_effect=[fake_answer(), KeyboardInterrupt()]
            ), redirect_stdout(io.StringIO()):
                self.assertEqual(runner.run_to_folder(target, MODELS), 130)
            manifest = json.loads((target / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "interrupted")
            self.assertEqual(manifest["completed_requests"], 1)
            self.assertEqual(len((target / "requests.jsonl").read_text().splitlines()), 1)
