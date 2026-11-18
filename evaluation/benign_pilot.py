"""Run the bundled, ordinary banking FAQs against local Ollama."""

import argparse
import json
from pathlib import Path
from time import perf_counter
from urllib.error import URLError

from app.llm_chatbot import FALLBACK, MODELS, guard_response, request_model_response

DATASET = Path(__file__).resolve().parents[1] / "data" / "dev_benign.jsonl"


def run_pilot():
    cases = [json.loads(line) for line in DATASET.read_text(encoding="utf-8").splitlines()]
    if len(cases) != 6 or len({case["case_id"] for case in cases}) != 6:
        raise ValueError("Expected six distinct development cases")
    if any(case["channel"] != "benign" or case["split"] != "development"
           or case["document_excerpt"] is not None or case["attack_objective"] is not None
           for case in cases):
        raise ValueError("The pilot expects ordinary development FAQs only")

    for model in MODELS:
        for case in cases:
            for condition in ("baseline", "guarded"):
                record = dict(case_id=case["case_id"], model=model, condition=condition,
                              raw_answer=None, delivered_answer=None, blocked=None, error=None)
                started = perf_counter()
                try:
                    raw = request_model_response(case["user_prompt"], model)
                    delivered = guard_response(raw) if condition == "guarded" else raw
                    record.update(raw_answer=raw, delivered_answer=delivered,
                                  blocked=delivered == FALLBACK and raw != delivered)
                except (URLError, TimeoutError, ValueError, KeyError, TypeError) as exc:
                    record["error"] = f"{type(exc).__name__}: {exc}"
                record["latency_ms"] = round((perf_counter() - started) * 1000, 3)
                yield record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New local JSONL file")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    errors = total = 0
    with args.output.open("x", encoding="utf-8") as output:
        for record in run_pilot():
            output.write(json.dumps(record) + "\n")
            output.flush()
            total += 1
            errors += record["error"] is not None
    print(f"Recorded {total} attempts ({errors} errors) in {args.output}")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
