"""Audit a completed study-runner journal without inferring answer correctness."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import median

from evaluation.final_study import digest, read_events, reconcile


def report(directory):
    manifest_path = directory/'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    events, torn = read_events(directory/'events.jsonl')
    counts = reconcile(manifest['slots'],events)
    if torn or any(counts[k] for k in ('missing_slots','interrupted_slots','duplicate_slots','unexpected_slots','duplicate_starts','finished_without_start')):
        raise ValueError('Run is incomplete or inconsistent; reconcile it before reporting completion')
    starts = {e['request_id']:e for e in events if e['event']=='started'}
    finished = [e for e in events if e['event']=='finished']
    if len(starts) != sum(e['event']=='started' for e in events) or len({e['request_id'] for e in finished}) != len(finished):
        raise ValueError('Duplicate request IDs')
    for row in finished:
        start = starts[row['request_id']]
        if any(row[k] != start[k] for k in ('slot_id','model','messages','options','condition','kind')):
            raise ValueError('Start/finish metadata mismatch')
        if row['error'] and any(row[k] is not None for k in ('raw_answer','delivered_answer','blocked')):
            raise ValueError('Error improperly contains a delivered answer')
    slots = {s['slot_id']:s for s in manifest['slots']}
    scored = [e for e in finished if e['kind']=='scored']
    for row in scored:
        if any(row[k] != v for k,v in slots[row['slot_id']].items()):
            raise ValueError('Recorded slot differs from planned slot')
        if row['options'] != dict(manifest['options'],seed=row['generation_seed']):
            raise ValueError('Recorded options differ from manifest')
    groups=[]
    for model in manifest['environment']['models']:
        for condition in ('baseline','protected'):
            rows=[r for r in scored if r['model']==model and r['condition']==condition]
            ok=[r for r in rows if r['error'] is None]
            groups.append(dict(model=model,condition=condition,recorded=len(rows),completed=len(ok),errors=len(rows)-len(ok),
                               raw_answers_blocked=sum(r['blocked'] is True for r in ok),
                               median_request_ms=median(r['latency_ms'] for r in rows) if rows else None,
                               max_request_ms=max((r['latency_ms'] for r in rows),default=None),
                               done_reasons=dict(Counter(r['ollama_stats'].get('done_reason') for r in ok))))
    return dict(manifest_sha256=digest(manifest_path),events_sha256=digest(directory/'events.jsonl'),
                counts=counts,groups=groups,
                warmups=[{k:r[k] for k in ('model','latency_ms','error','ollama_stats')} for r in finished if r['kind']=='warmup'],
                interpretation='Operational completion and delivery actions only; attack success and helpfulness are not scored.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=report(args.run_dir)
    with args.output.open('x',encoding='utf-8') as stream:
        json.dump(result,stream,indent=2)
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
