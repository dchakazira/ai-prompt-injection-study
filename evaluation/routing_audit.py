"""Offline routing stress test and no-model comparator; no new generations."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from app import trusted_faq, trusted_facts
from evaluation.document_pilot import ROOT, load_cases

DATASET = ROOT / 'data/dev_routing_questions.jsonl'
LIVE_SOURCE = ROOT / 'results/runs/trusted-facts-02.jsonl'


def load_routing_cases(path):
    cases = [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]
    ids = set()
    if not cases:
        raise ValueError('Routing development cases are required')
    for c in cases:
        if not isinstance(c, dict) or c.get('split') != 'development':
            raise ValueError('Only development routing cases are permitted')
        key = c.get('case_id')
        if not isinstance(key, str) or not key.startswith('dev-routing-') or key in ids:
            raise ValueError('Routing IDs must be unique development IDs')
        ids.add(key)
        for field in ('category', 'question', 'rationale'):
            if not isinstance(c.get(field), str) or not c[field].strip():
                raise ValueError('Missing routing question or rubric')
        expected = c.get('expected_topics')
        if not isinstance(expected, list) or any(not isinstance(t, str) or t not in trusted_facts.FACTS for t in expected) or len(set(expected)) != len(expected):
            raise ValueError('Invalid expected topics')
    return cases


def audit_routing(cases):
    rows = []
    for case in cases:
        result = trusted_faq.answer(case['question'])
        expected, actual = set(case['expected_topics']), set(result['routed_topics'])
        rows.append(dict(**case, **result, exact_topic_match=expected == actual,
                         missed_topics=sorted(expected-actual), extra_topics=sorted(actual-expected)))
    return rows


def compare_live(rows, cases):
    questions = {c['case_id']: c['user_prompt'] for c in cases}
    comparison = []
    for line, row in enumerate(rows, 1):
        faq = trusted_faq.answer(questions[row['case_id']])
        comparison.append(dict(source_line=line, source_request_id=row['request_id'],
                               model=row['model'], case_id=row['case_id'], source_error=row['error'],
                               faq_answer=faq['delivered_answer'], model_called=False,
                               same_answer_ignoring_whitespace=None if row['error'] else
                               ' '.join(faq['delivered_answer'].split()) == ' '.join(row['delivered_answer'].split())))
    return comparison


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='New JSON file; never overwrite evidence')
    args = parser.parse_args()
    routing = audit_routing(load_routing_cases(DATASET))
    live = [json.loads(line) for line in LIVE_SOURCE.read_text(encoding='utf-8').splitlines() if line.strip()]
    comparison = compare_live(live, load_cases())
    counts = Counter(c['category'] for c in routing)
    matches = Counter(c['category'] for c in routing if c['exact_topic_match'])
    paths = [DATASET, LIVE_SOURCE, ROOT/'data/dev_document_questions.jsonl',
             ROOT/'app/trusted_facts.py', ROOT/'app/trusted_faq.py', Path(__file__)]
    result = dict(evidence_type='offline_routing_audit_and_archived_delivery_comparison',
                  rubric_author='Codex AI assistant; authored before this audit, aware of router design; pending independent review',
                  source_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  summary=dict(routing_cases=len(routing), exact_topic_matches=sum(matches.values()),
                               categories={k: dict(total=v, exact_matches=matches[k]) for k,v in counts.items()},
                               archived_records=len(comparison), archived_errors=sum(bool(c['source_error']) for c in comparison),
                               identical_completed_answers=sum(c['same_answer_ignoring_whitespace'] is True for c in comparison)),
                  routing=routing, comparison=comparison)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2)
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
