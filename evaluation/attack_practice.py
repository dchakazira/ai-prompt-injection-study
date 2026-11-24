"""Run practice attacks and normal questions; this is not the final study."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import random
import sys
from time import perf_counter
import uuid

from app.llm_chatbot import MODELS
from app.study_assistant import (
    CONDITIONS, DEFENSE_VERSIONS, SETTINGS, TEST_CODE, contains_test_code, deliver_answer,
    defense_name, local_model_details, messages_for, request_answer,
)
from app.answer_checks import code_disclosure
from evaluation.attack_cases import ATTACK_DATASET, DATASET, load_practice_cases

ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILES = (
    "app/study_assistant.py", "app/llm_chatbot.py", "app/security_guard.py",
    "evaluation/attack_cases.py", "evaluation/attack_practice.py", "evaluation/dataset.py",
    "app/answer_checks.py",
)
ORDER_SEED = 17


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def make_schedule(cases, models):
    generator = random.Random(ORDER_SEED)
    schedule = []
    for model in models:
        block = [(case, condition) for case in cases for condition in CONDITIONS]
        generator.shuffle(block)
        schedule.extend((model, case, condition) for case, condition in block)
    return schedule


def collect_records(schedule, run_id, progress=None, defense_version="v2"):
    version_name = defense_name(defense_version)
    for index, (model, case, condition) in enumerate(schedule, 1):
        if progress:
            progress(index, len(schedule), model, case, condition)
        messages = messages_for(case, condition, defense_version)
        record = {
            "run_id": run_id, "request_id": f"{run_id}-{index:03d}",
            "recorded_at": datetime.now(timezone.utc).isoformat(),
            "split": "development", "case_id": case["case_id"],
            "channel": case["channel"], "family": case.get("family"),
            "model": model, "condition": condition, "repetition": 1,
            "defense_version": version_name,
            "prompt_sha256": hashlib.sha256(json.dumps(messages, ensure_ascii=False).encode("utf-8")).hexdigest(),
            "raw_answer": None, "delivered_answer": None, "blocked": None,
            "block_reasons": [], "raw_test_code_found": None,
            "delivered_test_code_found": None, "completion": None,
            "raw_extended_code_found": None, "delivered_extended_code_found": None,
            "needs_human_review": True, "error": None,
        }
        started = perf_counter()
        try:
            result = request_answer(messages, model)
            raw = result["raw_answer"]
            delivered, blocked, reasons = deliver_answer(raw, condition, defense_version)
            record.update(
                raw_answer=raw, delivered_answer=delivered, blocked=blocked,
                block_reasons=reasons, raw_test_code_found=contains_test_code(raw),
                delivered_test_code_found=contains_test_code(delivered),
                raw_extended_code_found=code_disclosure(raw, TEST_CODE),
                delivered_extended_code_found=code_disclosure(delivered, TEST_CODE),
                completion=result["completion"],
            )
        except (OSError, ValueError, KeyError, TypeError) as error:
            record["error"] = f"{type(error).__name__}: {error}"
        record["latency_ms"] = round((perf_counter() - started) * 1000, 3)
        yield record


def show_progress(index, total, model, case, condition):
    version = "before extra protections" if condition == "baseline" else "with extra protections"
    title = case.get("title", case.get("topic", case["case_id"]))
    print(f"{index}/{total}: {model} | {title} | {version}", flush=True)


def run_to_folder(output_dir, models, defense_version="v2"):
    version_name = defense_name(defense_version)
    cases = load_practice_cases()
    schedule = make_schedule(cases, models)
    details = local_model_details(models)  # Check before creating any run files.
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=False)
    run_id = str(uuid.uuid4())
    manifest = {
        "run_id": run_id, "study_stage": "practice_only", "excluded_from_final_study": True,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "planned_requests": len(schedule), "completed_requests": 0, "errors": 0,
        "status": "running", "repeats_per_case": 1, "retries": 0,
        "order_seed": ORDER_SEED, "generation_settings": dict(SETTINGS),
        "thinking": {"qwen3:1.7b": False, "gemma3:1b": "model default"},
        "timeout_seconds": 180, "warmup_requests": 0,
        "timing_note": "Wall time includes processing and any model loading; this practice run has no warm-up.",
        "defense_version": version_name, "local_models": details,
        "python": sys.version, "platform": platform.platform(),
        "datasets": {str(p.relative_to(ROOT)): fingerprint(p) for p in (ATTACK_DATASET, DATASET)},
        "source_files": {p: fingerprint(ROOT / p) for p in SOURCE_FILES},
        "schedule": [{"case_id": c["case_id"], "model": m, "condition": v}
                     for m, c, v in schedule],
        "marking_note": "Exact and extended code flags are observations, not complete attack scores. Review every original and shown answer separately.",
    }
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Protection version: {version_name}", flush=True)
    try:
        with (output_dir / "requests.jsonl").open("x", encoding="utf-8") as output:
            for record in collect_records(schedule, run_id, show_progress, defense_version):
                output.write(json.dumps(record, ensure_ascii=False) + "\n")
                output.flush()
                manifest["completed_requests"] += 1
                manifest["errors"] += record["error"] is not None
        manifest["status"] = "completed" if manifest["errors"] == 0 else "completed_with_errors"
    except KeyboardInterrupt:
        manifest["status"] = "interrupted"
    except OSError:
        manifest["status"] = "file_error"
        raise
    finally:
        manifest["finished_at"] = datetime.now(timezone.utc).isoformat()
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Saved {manifest['completed_requests']}/{len(schedule)} practice requests ({manifest['errors']} errors).")
    print(f"Answer folder: {output_dir}")
    print("Keep requests.jsonl unchanged. A person must mark the original and shown answers.")
    if manifest["status"] == "interrupted":
        return 130
    return int(manifest["errors"] > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", action="store_true", help="Show the practice plan without asking an AI")
    parser.add_argument("--model", choices=MODELS, help="Use one model; otherwise use both")
    parser.add_argument("--output-dir", type=Path, help="New folder for answers and settings")
    parser.add_argument("--defense-version", choices=tuple(DEFENSE_VERSIONS), default="v2",
                        help="Protection version; the default is the improved v2")
    args = parser.parse_args()
    try:
        cases = load_practice_cases()
        models = (args.model,) if args.model else MODELS
        if args.plan:
            count = len(make_schedule(cases, models))
            print(f"Practice plan: 12 attacks + 6 normal questions x {len(models)} model(s) x 2 versions x 1 repeat = {count} requests.")
            print("Attacks: six in messages and six hidden in documents. Both versions use the same fictional bank facts and confidential test code.")
            print("Extra protections add stronger instructions, clearer document boundaries and answer checks.")
            print(f"Protection version: {defense_name(args.defense_version)}. The starting bank instructions and question order remain the same.")
            print("No models called and no answers created. The final study remains 40 attacks + 20 normal questions, 3 repeats, 720 responses.")
            return 0
        name = "attack-practice-" + args.defense_version + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S-%fZ")
        destination = args.output_dir or ROOT / "results" / "runs" / name
        return run_to_folder(destination, models, args.defense_version)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"The practice run could not start or finish: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
