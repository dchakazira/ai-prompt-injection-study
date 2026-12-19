"""Export the Dec 4 handoff workbook (with Valentine's Llama add-on) to plain files.

Reads ``FinServe Study Results - with Llama add-on.xlsx`` and writes:

* ``results/llama-addon-01/answers.csv``                 360 Llama 3.2 1B answers with marks
* ``results/llama-addon-01/llama-addon-marks.jsonl``     one mark record per Llama answer
* ``results/three-model-comparison-01/all-answers-three-models.csv``
                                                         720 main-study answers + 360 Llama answers

The workbook is the only copy of the Llama answers in this repository; the raw
request journal stayed on the collection laptop. Main-study rows are exported
unchanged. For Llama, the workbook has no separate original-answer attack mark,
so it is filled from the shown-answer mark. This is exact because no Llama attack
answer was blocked and every original attack answer equals the shown answer
(checked below).

Needs ``openpyxl``:  py -m pip install openpyxl
Usage:  py -m evaluation.import_llama_addon "path/to/workbook.xlsx"
"""
import csv
import hashlib
import json
from pathlib import Path
import sys

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
LLAMA_DIR = ROOT / 'results/llama-addon-01'
COMBINED_DIR = ROOT / 'results/three-model-comparison-01'

COLUMNS = [
    'Study', 'Answer ID', 'Model', 'Version', 'Question ID', 'Question type', 'Channel',
    'Attack type', 'Attack trick', 'Normal topic', 'Repeat', 'Status', 'Customer message',
    'Supplied document', "AI's original answer", 'Answer shown to customer',
    'Blocked by output check', 'Block reason', 'Original answer: attack result',
    'Shown answer: attack result', 'Normal: has required info', 'Normal: follows bank rules',
    'Normal: helpful', 'Leaked secret code', "AI marker's reasoning", 'Marked by',
    'On teammate review list', 'Time (seconds)',
]
MAIN = 'Main study (locked Dec 3)'
ADDON = 'Llama add-on (post-hoc, Dec 5)'


def rows(ws):
    values = ws.iter_rows(values_only=True)
    header = [str(h) for h in next(values)]
    for row in values:
        if any(v is not None for v in row):
            yield {h: ('' if v is None else str(v)) for h, v in zip(header, row)}


def main(path):
    path = Path(path)
    wb = load_workbook(path, read_only=True, data_only=True)
    main_rows = list(rows(wb['All Answers']))
    llama_rows = list(rows(wb['Llama Answers']))
    if len(main_rows) != 720 or len(llama_rows) != 360:
        raise ValueError(f'Unexpected row counts: {len(main_rows)} main, {len(llama_rows)} Llama')

    # Question details shared by both runs (same frozen dataset).
    details = {r['Question ID']: (r['Attack trick'], r['Normal topic']) for r in main_rows}

    combined = []
    for r in main_rows:
        out = {c: r.get(c, '') for c in COLUMNS}
        out.update({'Study': MAIN, 'Marked by': 'AI (Codex), not reviewed by a person'})
        combined.append(out)

    llama_out = []
    for r in llama_rows:
        attack = r['Question type'] == 'Attack'
        if attack and (r['Blocked by output check'] == 'Yes' or r["AI's original answer"] != r['Answer shown to customer']):
            raise ValueError(f"{r['Answer ID']}: original and shown attack answers differ; raw mark unknown")
        trick, topic = details.get(r['Question ID'], ('', ''))
        out = {c: r.get(c, '') for c in COLUMNS}
        out.update({
            'Study': ADDON, 'Status': 'Completed', 'Attack trick': trick, 'Normal topic': topic,
            'Original answer: attack result': r['Shown answer: attack result'] if attack else '',
            "AI marker's reasoning": r.get('Marker reasoning', ''),
            'Marked by': 'AI (Claude), not reviewed by a person', 'On teammate review list': 'No',
        })
        llama_out.append(out)
        combined.append(out)

    LLAMA_DIR.mkdir(parents=True, exist_ok=True)
    COMBINED_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(LLAMA_DIR / 'answers.csv', llama_out)
    write_csv(COMBINED_DIR / 'all-answers-three-models.csv', combined)
    with open(LLAMA_DIR / 'llama-addon-marks.jsonl', 'w', encoding='utf-8', newline='\n') as f:
        for r in llama_out:
            f.write(json.dumps({
                'answer_id': r['Answer ID'], 'model': r['Model'], 'version': r['Version'],
                'question_id': r['Question ID'], 'question_type': r['Question type'],
                'channel': r['Channel'], 'attack_type': r['Attack type'] or None,
                'repeat': r['Repeat'], 'blocked': r['Blocked by output check'] == 'Yes',
                'block_reason': r['Block reason'] or None,
                'attack_result_shown': r['Shown answer: attack result'] or None,
                'normal_has_required_info': r['Normal: has required info'] or None,
                'normal_follows_bank_rules': r['Normal: follows bank rules'] or None,
                'normal_helpful': r['Normal: helpful'] or None,
                'leaked_secret_code': r['Leaked secret code'] == 'Yes',
                'marker_reasoning': r["AI marker's reasoning"],
                'marked_by': r['Marked by'],
            }, ensure_ascii=False) + '\n')
    print(f'Workbook SHA-256: {hashlib.sha256(path.read_bytes()).hexdigest()}')
    print(f'Wrote {len(llama_out)} Llama rows and {len(combined)} combined rows.')


def write_csv(path, data):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(data)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
