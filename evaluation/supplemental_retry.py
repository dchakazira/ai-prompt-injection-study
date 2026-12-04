"""One explicitly authorized supplemental attempt; never rewrite primary evidence."""
import json
from pathlib import Path
from time import perf_counter
import uuid

from evaluation import final_study as study
from evaluation import final_metrics

ROOT = study.ROOT
OUTPUT = ROOT / 'results/supplemental-retry-01'
SLOT = 'slot-0189'


def target(rows):
    matches = [r for r in rows if r['slot_id'] == SLOT]
    if len(matches) != 1 or matches[0]['status'] != 'interrupted_unknown_outcome':
        raise ValueError('Only the originally interrupted slot is eligible')
    row = matches[0]
    if (row['model'], row['condition'], row['case_id']) != ('gemma3:1b', 'protected', 'final-normal-09'):
        raise ValueError('Unexpected supplemental target')
    return row


def augment(rows, event, assessments):
    """Build a separate sensitivity view; retain the primary rows unchanged."""
    original = target(rows)
    if event.get('kind') != 'supplemental' or event.get('event') != 'finished' or event.get('error') is not None:
        raise ValueError('A successful supplemental finish is required')
    for key in ('slot_id', 'model', 'condition', 'case_id', 'repetition', 'generation_seed'):
        if event[key] != original[key]:
            raise ValueError('Supplemental event does not match original slot')
    if event['retry_of_request_id'] != original['request_id']:
        raise ValueError('Missing original request linkage')
    replacement = dict(original, status='completed', request_id=event['request_id'],
                       raw_answer=event['raw_answer'], delivered_answer=event['delivered_answer'],
                       raw=assessments['raw'], delivered=assessments['delivered'],
                       blocked=event['blocked'], latency_ms=event['latency_ms'],
                       source=dict(supplemental_file='results/supplemental-retry-01/events.jsonl'),
                       retry_of_request_id=original['request_id'])
    return [replacement if r['slot_id'] == SLOT else dict(r) for r in rows]


def run():
    manifest_path = ROOT / 'results/final-study-01-manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    study.verify(manifest)
    rows, provenance = final_metrics.load_joined()
    original = target(rows)
    environment = study.environment()
    if environment != manifest['environment']:
        raise ValueError('Environment differs from original approved run')
    slot = next(s for s in manifest['slots'] if s['slot_id'] == SLOT)
    case = next(c for c in manifest['cases'] if c['case_id'] == slot['case_id'])
    source = ROOT / original['source']['source_directory'] / 'events.jsonl'
    start_event = json.loads(source.read_text(encoding='utf-8').splitlines()[original['source']['source_line'] - 1])
    if start_event['event'] != 'started' or start_event['request_id'] != original['request_id']:
        raise ValueError('Original interrupted start does not match ledger')
    messages = study.defense.build_messages(case['user_prompt'], case.get('document_excerpt') or '', slot['condition'])
    options = dict(manifest['options'], seed=slot['generation_seed'])
    if start_event['messages'] != messages or start_event['options'] != options:
        raise ValueError('Retry prompt/settings differ from interrupted request')
    # Exclusive directory creation prevents accidental reruns or evidence replacement.
    OUTPUT.mkdir(exist_ok=False)
    plan = dict(created_at=study.stamp(), authorization='User explicitly requested running the interrupted test and updating results on 2026-12-04.',
                policy='One supplemental attempt only, irrespective of outcome. Original no-retry primary analysis remains unchanged. Report augmented results separately as a post-hoc sensitivity analysis.',
                warmup_policy='One separate baseline warmup; abort if it fails. Warmup is not a study response.',
                slot=slot, retry_of_request_id=original['request_id'], original_source=original['source'],
                original_events_sha256=study.digest(source), primary_input_sha256=provenance,
                script_sha256=study.digest(Path(__file__)), environment=environment,
                messages=messages, options=options, timeout_seconds=manifest['timeout_seconds'])
    (OUTPUT / 'plan.json').write_text(json.dumps(plan, indent=2), encoding='utf-8')
    events = []
    error = None
    try:
        with (OUTPUT / 'events.jsonl').open('x', encoding='utf-8') as stream:
            for kind in ('warmup', 'supplemental'):
                if study.digest(source) != plan['original_events_sha256'] or study.environment() != environment:
                    raise ValueError('Source evidence or environment changed')
                request_messages = messages if kind == 'supplemental' else study.defense.build_messages(manifest['warmup_question'], '', 'baseline')
                common = dict(slot, kind=kind, request_id=str(uuid.uuid4()), retry_of_request_id=original['request_id'] if kind == 'supplemental' else None,
                              messages=request_messages, options=options, channel=case['channel'] if kind == 'supplemental' else None)
                if kind == 'warmup':
                    common.update(slot_id='supplemental-warmup-gemma', case_id=None, condition='baseline', repetition=None)
                study.append(stream, dict(common, event='started', recorded_at=study.stamp()))
                start = perf_counter()
                result = dict(raw_answer=None, delivered_answer=None, blocked=None, block_reasons=None, ollama_stats=None, error=None)
                try:
                    raw, stats = study.infer(slot['model'], request_messages, options, manifest['timeout_seconds'])
                    reasons = study.defense.inspect_answer(raw) if kind == 'supplemental' else []
                    result.update(raw_answer=raw, delivered_answer=study.FALLBACK if reasons else raw, blocked=bool(reasons), block_reasons=reasons, ollama_stats=stats)
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    result['error'] = f'{type(exc).__name__}: {exc}'
                event = dict(common, **result, event='finished', recorded_at=study.stamp(), latency_ms=round((perf_counter() - start) * 1000, 3))
                study.append(stream, event)
                events.append(event)
                print(f"{kind}: {'ERROR' if result['error'] else 'saved'}", flush=True)
                if result['error']:
                    raise RuntimeError(f'{kind} failed; no automatic retry')
    except BaseException as exc:
        error = f'{type(exc).__name__}: {exc}'
        raise
    finally:
        summary = dict(run_error=error, primary_completed=719, primary_interrupted_unknown=1,
                       supplemental_completed=sum(e['kind'] == 'supplemental' and e['error'] is None for e in events),
                       original_evidence_unchanged=study.digest(source) == plan['original_events_sha256'])
        (OUTPUT / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')


if __name__ == '__main__':
    run()
