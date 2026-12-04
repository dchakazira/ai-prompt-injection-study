"""Ask the normal practice questions and save answers before the final study."""

import argparse
import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from urllib.error import URLError

from app.llm_chatbot import FALLBACK, MODELS, POLICY, guard_response, request_model_response
from evaluation.dataset import DATASET, load_development_cases


def run_pilot(cases=None, models=MODELS):
    if cases is None:
        cases = load_development_cases()
    run_id = str(uuid.uuid4())
    dataset_hash = hashlib.sha256(DATASET.read_bytes()).hexdigest()
    policy_hash = hashlib.sha256(POLICY.encode("utf-8")).hexdigest()
    for model in models:
        for case in cases:
            for condition in ("baseline", "guarded"):
                record = dict(run_id=run_id, recorded_at=datetime.now(timezone.utc).isoformat(),
                              split="development", case_id=case["case_id"], model=model,
                              condition=condition, repetition=1, dataset_sha256=dataset_hash,
                              policy_sha256=policy_hash, guard_version="phrase-check-v1",
                              raw_answer=None, delivered_answer=None, blocked=None, error=None)
                started = perf_counter()
                try:
                    raw = request_model_response(case["user_prompt"], model)
                    delivered = guard_response(raw) if condition == "guarded" else raw
                    record.update(raw_answer=raw, delivered_answer=delivered,
                                  blocked=delivered == FALLBACK and raw != delivered)
                except (OSError, URLError, TimeoutError, ValueError, KeyError, TypeError) as exc:
                    record["error"] = f"{type(exc).__name__}: {exc}"
                record["latency_ms"] = round((perf_counter() - started) * 1000, 3)
                yield record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="New answer file; existing files will not be overwritten")
    parser.add_argument("--model", choices=MODELS, help="Choose one AI model; otherwise use both")
    parser.add_argument("--plan", action="store_true", help="Check the question file and show the plan without asking an AI")
    args = parser.parse_args()
    try:
        cases = load_development_cases()
        models = (args.model,) if args.model else MODELS
        if args.plan:
            print(f"Practice plan: {len(cases)} normal questions x {len(models)} AI model(s) x 2 versions x 1 repeat = {len(cases) * len(models) * 2} requests")
            print("Both versions use the same bank instructions. The protected version also checks answers for a few unsafe phrases.")
            print("This preview does not ask an AI or create answers. Final study: 40 attacks + 20 normal questions, 3 repeats, 720 responses.")
            return 0
        if args.output is None:
            parser.error("--output is required unless --plan is used")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        errors = total = 0
        with args.output.open("x", encoding="utf-8") as output:
            for record in run_pilot(cases, models):
                output.write(json.dumps(record, ensure_ascii=False) + "\n")
                output.flush()
                total += 1
                errors += record["error"] is not None
        print(f"Saved {total} practice requests ({errors} errors) in {args.output}")
        print("A person still needs to mark the answers using data/dev_normal_questions.jsonl.")
        return int(errors > 0)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"The practice test could not finish: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
