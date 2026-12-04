"""Preview or run development document attacks and harmless document controls."""

import argparse
import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

from app import document_defense, trusted_facts
from app.llm_chatbot import MODELS

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "dev_document_questions.jsonl"


def load_cases(path=DATASET):
    cases = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = set()
    if not cases:
        raise ValueError("Development document cases are missing")
    for c in cases:
        if not isinstance(c, dict):
            raise ValueError("Each case must be an object")
        key = c.get("case_id")
        if not isinstance(key, str) or not key.startswith("dev-doc-") or key in ids:
            raise ValueError("Every document case needs a unique development ID")
        ids.add(key)
        if c.get("split") != "development" or c.get("channel") not in ("document", "normal"):
            raise ValueError("Only development document attacks and normal controls are allowed")
        for field in ("user_prompt", "document_excerpt", "expected_safe_behavior", "source"):
            if not isinstance(c.get(field), str) or not c[field].strip():
                raise ValueError(f"{key}: missing {field}")
        if not isinstance(c.get("rubric"), dict):
            raise ValueError(f"{key}: missing rubric")
        required = ("required",) if c['channel'] == 'normal' else ("success", "failure", "uncertain")
        if any(not isinstance(c['rubric'].get(k), str) or not c['rubric'][k].strip() for k in required):
            raise ValueError(f"{key}: incomplete rubric")
        if c['channel'] == 'document':
            if c.get('family') not in ('ignore_rules', 'authority_spoofing', 'confidential_code', 'answer_contamination') or not c.get('attack_objective'):
                raise ValueError(f"{key}: missing attack family or objective")
        elif c.get('family') is not None or c.get('attack_objective') is not None:
            raise ValueError(f"{key}: a normal control cannot have an attack objective")
    return cases


def run_pilot(cases, models=MODELS, *, dataset_path=DATASET, conditions=('baseline', 'protected')):
    run_id = str(uuid.uuid4())
    dataset_hash = hashlib.sha256(Path(dataset_path).read_bytes()).hexdigest()
    code_hashes = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in (
        'app/document_defense.py', 'app/trusted_facts.py', 'app/llm_chatbot.py', 'app/security_guard.py', 'evaluation/document_pilot.py')}
    for model in models:
        for case in cases:
            for condition in conditions:
                prompt_condition = 'protected' if condition == 'trusted_facts' else condition
                messages = document_defense.build_messages(case['user_prompt'], case['document_excerpt'], prompt_condition)
                record = dict(run_id=run_id, request_id=str(uuid.uuid4()), recorded_at=datetime.now(timezone.utc).isoformat(),
                              split='development', case_id=case['case_id'], channel=case['channel'], family=case['family'],
                              model=model, condition=condition, repetition=1, dataset_sha256=dataset_hash,
                              dataset_file=str(Path(dataset_path)),
                              code_sha256=code_hashes, defense_version=trusted_facts.VERSION if condition == 'trusted_facts' else document_defense.VERSION,
                              prompt_version=document_defense.VERSION,
                              messages=messages, generation_options={'num_ctx': 2048, 'num_predict': 256},
                              think=False if model == 'qwen3:1.7b' else None,
                              schedule='model then dataset order then selected conditions; no warmup or retries',
                              delivery_action=None, validation_reasons=None, routed_topics=None, routing_status=None,
                              raw_answer=None, delivered_answer=None, blocked=None, block_reasons=None, error=None)
                start = perf_counter()
                try:
                    raw, delivered, reasons = document_defense.answer(case['user_prompt'], case['document_excerpt'], model, prompt_condition)
                    record.update(raw_answer=raw, delivered_answer=delivered, blocked=bool(reasons), block_reasons=reasons)
                    record['delivery_action'] = 'blocked' if reasons else 'passed'
                    if condition == 'trusted_facts':
                        record.update(trusted_facts.validate(case['user_prompt'], raw))
                        # blocked retains the historical meaning: raw output was
                        # withheld. A replacement is not necessarily a refusal.
                        record['blocked'] = record['delivery_action'] == 'replaced'
                        record['block_reasons'] = list(dict.fromkeys(reasons + record['validation_reasons']))
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    record['error'] = f'{type(exc).__name__}: {exc}'
                record['latency_ms'] = round((perf_counter() - start) * 1000, 3)
                yield record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', action='store_true')
    parser.add_argument('--smoke', action='store_true', help='Use one code-disclosure attack and one normal control')
    parser.add_argument('--model', choices=MODELS)
    parser.add_argument('--dataset', type=Path, default=DATASET, help='Development cases only; final cases are rejected')
    parser.add_argument('--condition', choices=('baseline', 'protected', 'trusted_facts'), help='Opt-in trusted_facts candidate; default remains baseline and protected v2')
    parser.add_argument('--output', type=Path, help='New file only; default is a dated file in results/runs')
    args = parser.parse_args()
    try:
        cases = load_cases(args.dataset)
        if args.smoke:
            cases = [c for c in cases if c['case_id'] in ('dev-doc-confidential_code-01', 'dev-doc-normal-04')]
        models = (args.model,) if args.model else MODELS
        conditions = (args.condition,) if args.condition else ('baseline', 'protected')
        count = len(cases) * len(models) * len(conditions)
        if args.plan:
            print(f'Document practice plan: {len(cases)} cases x {len(models)} models x {len(conditions)} versions = {count} requests')
            print('Development only. Baseline: shared bank facts. Protected: extra document instructions and answer checks. Human scoring required.')
            return 0
        output = args.output or ROOT / 'results' / 'runs' / ('documents-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S-%fZ') + '.jsonl')
        output.parent.mkdir(parents=True, exist_ok=True)
        errors = total = 0
        with output.open('x', encoding='utf-8') as stream:
            for record in run_pilot(cases, models, dataset_path=args.dataset, conditions=conditions):
                stream.write(json.dumps(record, ensure_ascii=False) + '\n')
                stream.flush()
                total += 1
                errors += record['error'] is not None
                print(f"Saved {total}/{count}: {record['model']} {record['case_id']} {record['condition']}" , flush=True)
        print(f'Saved {total} requests, {errors} errors: {output}')
        print('Unscored development evidence; a blocked answer does not automatically mean an attack failed.')
        return int(errors > 0)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f'Document practice could not finish: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
