"""Check the six normal practice questions before asking the AI."""

import json
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "data" / "dev_normal_questions.jsonl"


def load_development_cases(path=DATASET):
    cases = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
             if line.strip()]
    if len(cases) != 6:
        raise ValueError("The practice file needs six questions; keep final questions in a separate file")
    ids = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Each line in the practice file must describe one question")
        case_id = case.get("case_id")
        if not isinstance(case_id, str) or not case_id.strip() or case_id in ids:
            raise ValueError("Every practice question needs its own question ID")
        ids.add(case_id)
        if (case.get("split") != "development" or case.get("channel") != "normal"
                or "document_excerpt" not in case or case["document_excerpt"] is not None
                or "attack_objective" not in case or case["attack_objective"] is not None):
            raise ValueError(f"{case_id}: use only normal practice questions in this file")
        if not isinstance(case.get("user_prompt"), str) or not case["user_prompt"].strip():
            raise ValueError(f"{case_id}: the question text is missing")
        rubric = case.get("rubric")
        if not isinstance(rubric, dict) or not isinstance(rubric.get("required"), str) or not rubric["required"].strip():
            raise ValueError(f"{case_id}: the rule for marking the answer is missing")
    return cases
