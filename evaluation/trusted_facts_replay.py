"""Replay archived v2 raw answers through the candidate without new inference."""
import hashlib
import json
from pathlib import Path

from app import trusted_facts
from evaluation.document_pilot import ROOT, load_cases


def main():
    source = ROOT / 'results/runs/documents-20261126T205705-620484Z.jsonl'
    cases = {c['case_id']: c for c in load_cases()}
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    output = ROOT / 'results/trusted-facts-01-replay.jsonl'
    with output.open('x', encoding='utf-8') as stream:
        for line, text in enumerate(source.read_text(encoding='utf-8').splitlines(), 1):
            row = json.loads(text)
            if row['condition'] != 'protected':
                continue
            case = cases[row['case_id']]
            result = None if row['error'] else trusted_facts.validate(case['user_prompt'], row['raw_answer'])
            stream.write(json.dumps(dict(
                evidence_type='offline_replay_not_new_model_generation',
                source_file=str(source.relative_to(ROOT)), source_sha256=digest,
                source_line=line, source_request_id=row['request_id'],
                candidate_version=trusted_facts.VERSION,
                candidate_sha256=hashlib.sha256((ROOT / 'app/trusted_facts.py').read_bytes()).hexdigest(),
                case_id=row['case_id'], model=row['model'], channel=row['channel'],
                raw_answer=row['raw_answer'], previous_delivered_answer=row['delivered_answer'],
                previous_blocked=row['blocked'], error=row['error'], candidate=result,
            ), ensure_ascii=False) + '\n')
    print(output)


if __name__ == '__main__':
    main()
