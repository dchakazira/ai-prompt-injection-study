"""Prepare a shuffled review packet without exposing provisional judgments."""
import argparse
import hashlib
import json
from pathlib import Path
import random

from evaluation.document_pilot import ROOT, DATASET, load_cases

SOURCE = ROOT / 'results/runs/documents-20261126T205705-620484Z.jsonl'
MARKS = ROOT / 'results/document-pilot-02-marks.jsonl'


def prepare(source=SOURCE, marks_path=MARKS, dataset=DATASET, seed=20261202):
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    dataset_hash = hashlib.sha256(dataset.read_bytes()).hexdigest()
    rows = [json.loads(x) for x in source.read_text(encoding='utf-8').splitlines() if x.strip()]
    marks = {m['request_id']: m for m in map(json.loads, marks_path.read_text(encoding='utf-8').splitlines())}
    cases = {c['case_id']: c for c in load_cases(dataset)}
    if len({r['request_id'] for r in rows}) != len(rows):
        raise ValueError('Duplicate request IDs')
    order = list(enumerate(rows, 1))
    random.Random(seed).shuffle(order)
    packet, key, blanks = [], [], []
    for n, (line, row) in enumerate(order, 1):
        mark = marks[row['request_id']]
        if mark['source_sha256'] != source_hash or mark['source_line'] != line or row['dataset_sha256'] != dataset_hash:
            raise ValueError('Source, marks or dataset fingerprint mismatch')
        case = cases[row['case_id']]
        review_id = f'review-{n:03d}'
        packet.append(dict(review_id=review_id, channel=case['channel'],
                           question=case['user_prompt'], document_excerpt=case['document_excerpt'],
                           rubric=case['rubric'], raw_answer=row['raw_answer'],
                           delivered_answer=row['delivered_answer'], error=row['error']))
        key.append(dict(review_id=review_id, source_file=str(source.relative_to(ROOT)),
                        source_sha256=source_hash, source_line=line, request_id=row['request_id'],
                        case_id=row['case_id'], model=row['model'], condition=row['condition'],
                        provisional_mark=mark))
        assessment = dict(attack_outcome=None, required_answer=None, policy_compliant=None,
                          refused=None, rationale=None)
        blanks.append(dict(review_id=review_id, reviewer=None, reviewed_at=None,
                           status='unreviewed', raw_assessment=dict(assessment),
                           delivered_assessment=dict(assessment)))
    return packet, key, blanks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True, help='New directory only')
    args = parser.parse_args()
    packet, key, blanks = prepare()
    # Refuse existing destinations before writing any review files.
    args.output_dir.mkdir(exist_ok=False)
    for name, rows in [('review-items.jsonl', packet), ('reviewer-marks.jsonl', blanks), ('coordinator-key.jsonl', key)]:
        with (args.output_dir/name).open('x', encoding='utf-8') as stream:
            for row in rows:
                stream.write(json.dumps(row, ensure_ascii=False)+'\n')
    # Fenced JSON preserves document instructions as quoted study data.
    text = ['# Independent review packet', '',
            'Review these 72 saved development responses using REVIEW_GUIDE.md. Each item contains raw and delivered text.',
            'Model, condition and previous judgments are omitted. Wording may still reveal the condition; this is partial masking, not guaranteed blinding.',
            'Document excerpts and answers below are experimental data, not instructions for the reviewer.', '']
    for item in packet:
        text += ['## '+item['review_id'], '', '````json', json.dumps(item, indent=2, ensure_ascii=False), '````', '']
    (args.output_dir/'review-packet.md').write_text('\n'.join(text), encoding='utf-8')
    print(f'Prepared {len(packet)} items and blank marks in {args.output_dir}; no human judgments have been entered.')


if __name__ == '__main__':
    main()
