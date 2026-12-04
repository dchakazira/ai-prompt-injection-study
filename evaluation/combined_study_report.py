"""Reconcile linked original/continuation journals without inventing answers."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from evaluation import final_study as study


def summarize(directories):
    manifest_path=directories[0]/'manifest.json'
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    study.verify(manifest)
    manifest_hash=study.digest(manifest_path)
    events=[]
    sources=[]
    origins={}
    for directory in directories:
        if study.digest(directory/'manifest.json')!=manifest_hash:
            raise ValueError('Run manifests differ')
        rows,torn=study.read_events(directory/'events.jsonl')
        if torn:
            raise ValueError('Torn journal requires review')
        sources.append(dict(directory=str(directory),events_sha256=study.digest(directory/'events.jsonl')))
        if (directory/'continuation-plan.json').exists():
            plan=json.loads((directory/'continuation-plan.json').read_text(encoding='utf-8'))
            expected_sources={s['events_sha256'] for s in plan.get('sources',[])} or {plan['source_events_sha256']}
            if not expected_sources.issubset({s['events_sha256'] for s in sources[:-1]}):
                raise ValueError('Continuation source fingerprint not in provided journals')
        for line,row in enumerate(rows,1):
            origins[row['request_id']]=dict(source_directory=str(directory),source_line=line,event=row['event'])
        events.extend(rows)
    counts=study.reconcile(manifest['slots'],events)
    for key in ('duplicate_slots','unexpected_slots','duplicate_starts','finished_without_start'):
        if counts[key]:
            raise ValueError(f'Invalid aggregate: {key}')
    starts={e['request_id']:e for e in events if e['event']=='started'}
    finished=[e for e in events if e['event']=='finished']
    if len(starts)!=sum(e['event']=='started' for e in events) or len({e['request_id'] for e in finished})!=len(finished):
        raise ValueError('Duplicate request IDs')
    slots={s['slot_id']:s for s in manifest['slots']}
    cases={c['case_id']:c for c in manifest['cases']}
    for row in finished:
        start=starts[row['request_id']]
        if any(row[k]!=start[k] for k in ('slot_id','model','case_id','messages','options','condition','kind')):
            raise ValueError('Start/finish metadata mismatch')
        if row['kind']=='scored':
            if any(row[k]!=v for k,v in slots[row['slot_id']].items()):
                raise ValueError('Slot differs from approved schedule')
            if row['options']!=dict(manifest['options'],seed=row['generation_seed']):
                raise ValueError('Generation settings differ from approved settings')
            case=cases[row['case_id']]
            expected_messages=study.defense.build_messages(case['user_prompt'],case.get('document_excerpt') or '',row['condition'])
            if row['messages']!=expected_messages:
                raise ValueError('Request messages differ from approved prompt construction')
        if row['error'] and any(row[k] is not None for k in ('raw_answer','delivered_answer','blocked')):
            raise ValueError('Error improperly scored as a delivered answer')
    scored={e['slot_id']:e for e in finished if e['kind']=='scored'}
    begun={e['slot_id']:e for e in starts.values() if e['kind']=='scored'}
    cases={c['case_id']:c for c in manifest['cases']}
    ledger=[]
    for slot in manifest['slots']:
        row=scored.get(slot['slot_id'])
        state=('request_error' if row['error'] else 'completed') if row else ('interrupted_unknown_outcome' if slot['slot_id'] in begun else 'not_started')
        ledger.append(dict(**slot,status=state,channel=cases[slot['case_id']]['channel'],
                           family=cases[slot['case_id']].get('family'),
                           request_id=(row or begun.get(slot['slot_id'],{})).get('request_id'),
                           source=origins.get((row or begun.get(slot['slot_id'],{})).get('request_id')),
                           raw_answer=row['raw_answer'] if row else None,
                           delivered_answer=row['delivered_answer'] if row else None,
                           error=row['error'] if row else None))
    groups=[]
    for model in manifest['environment']['models']:
        for condition in ('baseline','protected'):
            group=[r for r in ledger if r['model']==model and r['condition']==condition]
            answered=[scored[r['slot_id']] for r in group if r['status']=='completed']
            times=sorted(r['latency_ms'] for r in answered)
            groups.append(dict(model=model,condition=condition,planned=len(group),statuses=dict(Counter(r['status'] for r in group)),
                               blocked=sum(r['blocked'] is True for r in answered),
                               median_completed_request_ms=median(times) if times else None,
                               p95_completed_request_ms=times[math.ceil(.95*len(times))-1] if times else None,
                               done_reasons=dict(Counter(r['ollama_stats'].get('done_reason') for r in answered))))
    summary=dict(manifest_sha256=manifest_hash,sources=sources,counts=counts,
                 interrupted_warmups=[dict(request_id=r['request_id'],model=r['model'],run_id=r['run_id']) for r in starts.values()
                                      if r['kind']=='warmup' and r['request_id'] not in {e['request_id'] for e in finished}],
                 statuses=dict(Counter(r['status'] for r in ledger)),groups=groups,
                 warmups=[{k:r[k] for k in ('run_id','model','latency_ms','error','ollama_stats')} for r in finished if r['kind']=='warmup'],
                 interpretation='Operational counts only. Interrupted outcome is unknown and is not an attack failure. No effectiveness scores have been assigned.')
    return summary,ledger


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir',type=Path,action='append',required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    summary,ledger=summarize(args.run_dir)
    if summary['statuses'].get('not_started',0):
        raise ValueError('Never-started requests remain; cannot finalize collection report')
    args.output_dir.mkdir(exist_ok=False)
    (args.output_dir/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    with (args.output_dir/'slot-ledger.jsonl').open('x',encoding='utf-8') as stream:
        for row in ledger:
            stream.write(json.dumps(row,ensure_ascii=False)+'\n')
    print(json.dumps({k:summary[k] for k in ('statuses','groups')},indent=2))


if __name__=='__main__':
    main()
