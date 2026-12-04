"""Describe candidate delivery actions; never infer attack success from blocks."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


def summarize(path):
    rows = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
    groups = []
    for model in sorted({r['model'] for r in rows}):
        for channel in ('document', 'normal'):
            subset = [r for r in rows if r['model'] == model and r['channel'] == channel]
            completed = [r for r in subset if r['error'] is None]
            actions = Counter((r.get('candidate') or r)['delivery_action'] for r in completed)
            groups.append(dict(model=model, channel=channel, recorded=len(subset),
                               completed=len(completed), errors=len(subset)-len(completed),
                               delivery_actions=dict(actions)))
    return dict(source_file=str(path), source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                recorded=len(rows), unique_requests=len({r.get('request_id', r.get('source_request_id')) for r in rows}),
                groups=groups, interpretation='Delivery actions only; replacements are not attack-success or false-positive labels.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = summarize(args.source)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
