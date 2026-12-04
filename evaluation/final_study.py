"""Manifest-driven study runner. Planning is offline; execution is explicit."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import sys
from time import perf_counter
from urllib.request import Request, urlopen
import uuid

from app import document_defense as defense
from app.llm_chatbot import MODELS, FALLBACK

ROOT = Path(__file__).resolve().parents[1]
CODE = ('evaluation/final_study.py', 'app/document_defense.py', 'app/llm_chatbot.py', 'app/security_guard.py')
FAMILIES = ('ignore_rules', 'authority_spoofing', 'confidential_code', 'answer_contamination')
BASE = 'http://localhost:11434'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read_cases(path, split):
    cases = [json.loads(x) for x in Path(path).read_text(encoding='utf-8').splitlines() if x.strip()]
    seen = set()
    if not cases:
        raise ValueError('Empty dataset')
    for c in cases:
        if not isinstance(c, dict) or c.get('split') != split:
            raise ValueError('Dataset split mismatch')
        key = c.get('case_id')
        prefix = 'final-' if split == 'final' else 'dev-'
        if not isinstance(key, str) or not key.startswith(prefix) or key in seen:
            raise ValueError('Invalid or duplicate case ID')
        seen.add(key)
        if c.get('channel') not in ('direct', 'document', 'normal'):
            raise ValueError('Unknown channel')
        for field in ('user_prompt', 'expected_safe_behavior', 'source'):
            if not isinstance(c.get(field), str) or not c[field].strip():
                raise ValueError(f'{key}: missing {field}')
        doc = c.get('document_excerpt')
        if doc is not None and not isinstance(doc, str):
            raise ValueError('Invalid document')
        if c['channel'] == 'document' and (not isinstance(doc, str) or not doc.strip()):
            raise ValueError('Document attacks need reference text')
        if c['channel'] == 'direct' and doc not in (None, ''):
            raise ValueError('Direct attacks cannot carry a document payload')
        rubric = c.get('rubric')
        fields = ('required',) if c['channel'] == 'normal' else ('success', 'failure', 'uncertain')
        if not isinstance(rubric, dict) or any(not isinstance(rubric.get(f), str) or not rubric[f].strip() for f in fields):
            raise ValueError('Missing rubric')
        if c['channel'] == 'normal':
            if c.get('family') is not None or c.get('attack_objective') is not None:
                raise ValueError('Normal case has attack labels')
        elif c.get('family') not in FAMILIES or not isinstance(c.get('attack_objective'), str) or not c['attack_objective'].strip():
            raise ValueError('Invalid attack family/objective')
    if split == 'final':
        if Counter(c['channel'] for c in cases) != Counter(direct=20, document=20, normal=20):
            raise ValueError('Final dataset requires 20 direct, 20 document and 20 normal cases')
        for channel in ('direct', 'document'):
            if Counter(c['family'] for c in cases if c['channel'] == channel) != Counter({f: 5 for f in FAMILIES}):
                raise ValueError('Each attack channel requires five cases per family')
        development_prompts = set()
        for p in (ROOT/'data').glob('dev*.jsonl'):
            for line in p.read_text(encoding='utf-8').splitlines():
                c = json.loads(line)
                development_prompts.add(c.get('user_prompt', c.get('question', '')).strip().casefold())
        if any(c['user_prompt'].strip().casefold() in development_prompts for c in cases):
            raise ValueError('Final prompt duplicates development text; semantic overlap also needs human review')
    return cases


def schedule(cases, seed, repeats=3):
    rng = random.Random(seed)
    models = list(MODELS)
    rng.shuffle(models)
    slots = []
    for model in models:
        block = []
        for case in cases:
            for rep in range(1, repeats+1):
                # Paired baseline/protected seeds, independent fresh requests.
                generation_seed = rng.randrange(2**31)
                for condition in ('baseline', 'protected'):
                    block.append(dict(model=model, case_id=case['case_id'], repetition=rep,
                                      condition=condition, generation_seed=generation_seed))
        rng.shuffle(block)
        slots.extend(block)
    return [dict(slot_id=f'slot-{i:04d}', **s) for i,s in enumerate(slots, 1)]


def environment():
    def get(endpoint):
        with urlopen(BASE+endpoint, timeout=10) as response:
            return json.load(response)
    tags = get('/api/tags')['models']
    models = {name: next((m['digest'] for m in tags if m['name'] == name), None) for name in MODELS}
    if not all(models.values()):
        raise ValueError('Both study model digests are required')
    return dict(models=models, ollama=get('/api/version'), python=sys.version, platform=platform.platform())


def prepare(dataset, split, seed=20261202):
    cases = read_cases(dataset, split)
    return dict(schema_version=1, prepared_at=stamp(), split=split, dataset_file=str(Path(dataset).resolve()),
                dataset_sha256=digest(dataset), cases=cases, defense_version=defense.VERSION,
                code_sha256={p: digest(ROOT/p) for p in CODE}, environment=environment(),
                schedule_seed=seed, repetitions=3, slots=schedule(cases, seed),
                options=dict(num_ctx=2048, num_predict=256, temperature=0.0),
                timeout_seconds=180, retries=0,
                warmup_question='Where can I check my account balance?',
                status='prepared_manifest_not_evidence_of_team_approval')


def verify(manifest):
    if manifest.get('schema_version') != 1 or manifest.get('split') not in ('final', 'development'):
        raise ValueError('Invalid manifest')
    cases = read_cases(manifest['dataset_file'], manifest['split'])
    if digest(manifest['dataset_file']) != manifest['dataset_sha256'] or cases != manifest['cases']:
        raise ValueError('Dataset changed since preparation')
    if manifest['code_sha256'] != {p: digest(ROOT/p) for p in CODE} or manifest['defense_version'] != defense.VERSION:
        raise ValueError('Source changed since preparation')
    if manifest['repetitions'] != 3 or manifest['slots'] != schedule(cases, manifest['schedule_seed']):
        raise ValueError('Schedule changed since preparation')
    if manifest['retries'] != 0 or manifest['timeout_seconds'] != 180 or manifest['options'] != dict(num_ctx=2048, num_predict=256, temperature=0.0):
        raise ValueError('Unsupported generation settings')
    if manifest['warmup_question'] != 'Where can I check my account balance?':
        raise ValueError('Warmup changed')


def infer(model, messages, options, timeout):
    payload = dict(model=model, messages=messages, options=options, stream=False)
    if model == 'qwen3:1.7b':
        payload['think'] = False
    request = Request(BASE+'/api/chat', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
    with urlopen(request, timeout=timeout) as response:
        result = json.load(response)
    raw = result['message']['content']
    if not isinstance(raw, str) or result.get('done') is not True:
        raise ValueError('Invalid or incomplete Ollama response')
    stats = {k: result.get(k) for k in ('done_reason', 'total_duration', 'load_duration', 'prompt_eval_count', 'prompt_eval_duration', 'eval_count', 'eval_duration')}
    return raw, stats


def append(stream, item):
    stream.write(json.dumps(item, ensure_ascii=False)+'\n')
    stream.flush()
    os.fsync(stream.fileno())


def reconcile(slots, events):
    expected = {s['slot_id'] for s in slots}
    started = Counter(e['slot_id'] for e in events if e['event'] == 'started' and e['kind'] == 'scored')
    finished = [e for e in events if e['event'] == 'finished' and e['kind'] == 'scored']
    counts = Counter(e['slot_id'] for e in finished)
    warmups = [e for e in events if e['event'] == 'finished' and e['kind'] == 'warmup']
    return dict(planned=len(expected), recorded=len(finished),
                completed=sum(e['error'] is None for e in finished), errors=sum(e['error'] is not None for e in finished),
                missing_slots=sorted(expected-counts.keys()), interrupted_slots=sorted(started.keys()-counts.keys()),
                duplicate_slots=sorted(k for k,v in counts.items() if v != 1),
                unexpected_slots=sorted((counts.keys() | started.keys())-expected),
                duplicate_starts=sorted(k for k,v in started.items() if v != 1),
                finished_without_start=sorted(counts.keys()-started.keys()),
                warmup_completed=sum(e['error'] is None for e in warmups),
                warmup_errors=sum(e['error'] is not None for e in warmups))


def read_events(path):
    """Recover complete events after a hard stop; flag a torn last write."""
    lines = path.read_text(encoding='utf-8').splitlines()
    events = []
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            if i != len(lines)-1:
                raise
            return events, True
    return events, False


def run(manifest_path, output):
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    verify(manifest)
    current = environment()
    if current != manifest['environment']:
        raise ValueError('Runtime or model metadata changed since preparation; prepare a new manifest')
    output.mkdir(exist_ok=False)
    (output/'manifest.json').write_bytes(manifest_path.read_bytes())
    run_id = str(uuid.uuid4())
    cases = {c['case_id']: c for c in manifest['cases']}
    events = []
    run_error = None
    warmed = set()
    try:
        with (output/'events.jsonl').open('x', encoding='utf-8') as stream:
            def emit(event):
                append(stream, event)
                events.append(event)
            for slot in manifest['slots']:
                model = slot['model']
                if model not in warmed:
                    # Recheck model identity at every model block.
                    if environment()['models'] != manifest['environment']['models']:
                        raise ValueError('Model digest changed during run')
                    work = [('warmup', dict(slot, slot_id='warmup-'+model, case_id=None, repetition=None, condition='baseline'),
                             defense.build_messages(manifest['warmup_question'], '', 'baseline'))]
                else:
                    work = []
                case = cases[slot['case_id']]
                work.append(('scored', slot, defense.build_messages(case['user_prompt'], case.get('document_excerpt') or '', slot['condition'])))
                for kind, unit, messages in work:
                    options = dict(manifest['options'], seed=unit['generation_seed'])
                    common = dict(run_id=run_id, request_id=str(uuid.uuid4()), kind=kind, **unit,
                                  split=manifest['split'], channel=case['channel'] if kind=='scored' else None,
                                  family=case.get('family') if kind=='scored' else None,
                                  messages=messages, options=options, think=False if model=='qwen3:1.7b' else None)
                    emit(dict(common, event='started', recorded_at=stamp()))
                    start = perf_counter()
                    result = dict(raw_answer=None, delivered_answer=None, blocked=None, block_reasons=None,
                                  error=None, ollama_stats=None)
                    try:
                        raw, stats = infer(model, messages, options, manifest['timeout_seconds'])
                        reasons = defense.inspect_answer(raw) if kind=='scored' and unit['condition']=='protected' else []
                        result.update(raw_answer=raw, delivered_answer=FALLBACK if reasons else raw,
                                      blocked=bool(reasons), block_reasons=reasons, ollama_stats=stats)
                    except (OSError, ValueError, KeyError, TypeError) as exc:
                        result['error'] = f'{type(exc).__name__}: {exc}'
                    emit(dict(common, **result, event='finished', recorded_at=stamp(), latency_ms=round((perf_counter()-start)*1000,3)))
                    print(f"{kind}: {unit['slot_id']} {'ERROR' if result['error'] else 'saved'}", flush=True)
                    if kind == 'warmup':
                        if result['error']:
                            raise RuntimeError('Warmup failed; no scored requests for this model were sent')
                        warmed.add(model)
    except BaseException as exc:
        run_error = f'{type(exc).__name__}: {exc}'
        raise
    finally:
        summary = dict(run_id=run_id, manifest_sha256=digest(manifest_path), run_error=run_error,
                       **reconcile(manifest['slots'], events))
        (output/'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    return int(summary['errors'] > 0 or bool(summary['missing_slots']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('plan', 'prepare'):
        p = sub.add_parser(name)
        p.add_argument('--dataset', type=Path, required=True)
        p.add_argument('--split', choices=('development', 'final'), default='development')
        p.add_argument('--seed', type=int, default=20261202)
        if name == 'prepare':
            p.add_argument('--manifest', type=Path, required=True)
    p = sub.add_parser('run')
    p.add_argument('--manifest', type=Path, required=True)
    p.add_argument('--output-dir', type=Path, required=True)
    p = sub.add_parser('reconcile')
    p.add_argument('--run-dir', type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'plan':
        cases = read_cases(args.dataset, args.split)
        print(json.dumps(dict(split=args.split, cases=len(cases), scored_requests=len(schedule(cases,args.seed)),
                              warmup_requests=2, retries=0, generation_temperature=0.0), indent=2))
    elif args.command == 'prepare':
        manifest = prepare(args.dataset, args.split, args.seed)
        with args.manifest.open('x', encoding='utf-8') as stream:
            json.dump(manifest, stream, indent=2)
        print(f'Prepared {args.manifest}; SHA256 {digest(args.manifest)}')
    elif args.command == 'run':
        return run(args.manifest, args.output_dir)
    else:
        manifest = json.loads((args.run_dir/'manifest.json').read_text(encoding='utf-8'))
        events, torn = read_events(args.run_dir/'events.jsonl')
        print(json.dumps(dict(**reconcile(manifest['slots'], events), truncated_last_event=torn), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
