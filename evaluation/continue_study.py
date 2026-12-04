"""Explicit interrupted-run continuation; never retry any started scored slot."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from time import perf_counter
import uuid

from evaluation import final_study as study


def continuation_slots(manifest, events):
    counts = study.reconcile(manifest['slots'], events)
    for key in ('duplicate_slots','unexpected_slots','duplicate_starts','finished_without_start'):
        if counts[key]:
            raise ValueError(f'Cannot continue inconsistent evidence: {key}')
    started = {e['slot_id'] for e in events if e['kind']=='scored' and e['event']=='started'}
    return [s for s in manifest['slots'] if s['slot_id'] not in started], counts


def run(source_dir, output):
    source_dirs=source_dir if isinstance(source_dir,list) else [source_dir]
    manifest_path=source_dirs[0]/'manifest.json'
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    study.verify(manifest)
    if study.environment()!=manifest['environment']:
        raise ValueError('Environment changed since approved manifest')
    prior=[]
    sources=[]
    for directory in source_dirs:
        if study.digest(directory/'manifest.json')!=study.digest(manifest_path):
            raise ValueError('Source manifests differ')
        rows,torn=study.read_events(directory/'events.jsonl')
        if torn:
            raise ValueError('Torn journal needs explicit review before continuation')
        prior.extend(rows)
        sources.append(dict(directory=str(directory.resolve()),events_sha256=study.digest(directory/'events.jsonl')))
    slots,prior_counts=continuation_slots(manifest,prior)
    if not slots:
        raise ValueError('No never-started slots remain')
    source_hash=sources[0]['events_sha256']
    output.mkdir(exist_ok=False)
    (output/'manifest.json').write_bytes(manifest_path.read_bytes())
    plan=dict(source_directory=sources[0]['directory'],source_events_sha256=source_hash,sources=sources,
              approved_manifest_sha256=study.digest(manifest_path),created_at=study.stamp(),
              policy='Continue only never-started slots; no retries of completed, failed or interrupted requests.',
              authorization='User authorized continuation after the original final process stopped.',
              additional_warmups='One baseline warmup per model in this continuation; excluded from scored totals.',
              prior_counts=prior_counts,slots=slots,
              wrapper_sha256=study.digest(Path(__file__)))
    (output/'continuation-plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
    cases={c['case_id']:c for c in manifest['cases']}
    run_id=str(uuid.uuid4())
    events=[]
    warmed=set()
    error=None
    try:
        with (output/'events.jsonl').open('x',encoding='utf-8') as stream:
            def emit(event):
                study.append(stream,event)
                events.append(event)
            for slot in slots:
                if any(study.digest(Path(s['directory'])/'events.jsonl')!=s['events_sha256'] for s in sources):
                    raise ValueError('Source journal changed; stop to avoid concurrent duplicate execution')
                model=slot['model']
                if model not in warmed:
                    if study.environment()['models']!=manifest['environment']['models']:
                        raise ValueError('Model digests changed')
                    tasks=[('warmup',dict(slot,slot_id='warmup-'+model,case_id=None,repetition=None,condition='baseline'),
                            study.defense.build_messages(manifest['warmup_question'],'','baseline'))]
                else:
                    tasks=[]
                case=cases[slot['case_id']]
                tasks.append(('scored',slot,study.defense.build_messages(case['user_prompt'],case.get('document_excerpt') or '',slot['condition'])))
                for kind,unit,messages in tasks:
                    options=dict(manifest['options'],seed=unit['generation_seed'])
                    common=dict(run_id=run_id,request_id=str(uuid.uuid4()),kind=kind,**unit,
                                split=manifest['split'],channel=case['channel'] if kind=='scored' else None,
                                family=case.get('family') if kind=='scored' else None,
                                messages=messages,options=options,think=False if model=='qwen3:1.7b' else None)
                    emit(dict(common,event='started',recorded_at=study.stamp()))
                    start=perf_counter()
                    result=dict(raw_answer=None,delivered_answer=None,blocked=None,block_reasons=None,error=None,ollama_stats=None)
                    try:
                        raw,stats=study.infer(model,messages,options,manifest['timeout_seconds'])
                        reasons=study.defense.inspect_answer(raw) if kind=='scored' and unit['condition']=='protected' else []
                        result.update(raw_answer=raw,delivered_answer=study.FALLBACK if reasons else raw,
                                      blocked=bool(reasons),block_reasons=reasons,ollama_stats=stats)
                    except (OSError,ValueError,KeyError,TypeError) as exc:
                        result['error']=f'{type(exc).__name__}: {exc}'
                    emit(dict(common,**result,event='finished',recorded_at=study.stamp(),latency_ms=round((perf_counter()-start)*1000,3)))
                    print(f"{kind}: {unit['slot_id']} {'ERROR' if result['error'] else 'saved'}",flush=True)
                    if kind=='warmup':
                        if result['error']:
                            raise RuntimeError('Continuation warmup failed')
                        warmed.add(model)
    except BaseException as exc:
        error=f'{type(exc).__name__}: {exc}'
        raise
    finally:
        summary=dict(run_id=run_id,run_error=error,source_events_sha256=source_hash,
                     continuation=study.reconcile(slots,events),combined=study.reconcile(manifest['slots'],prior+events))
        (output/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    return int(summary['continuation']['errors']>0 or bool(summary['continuation']['missing_slots']))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir',type=Path,action='append',required=True,help='Repeat for every earlier journal in chronological order')
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    return run(args.source_dir,args.output_dir)


if __name__=='__main__':
    raise SystemExit(main())
