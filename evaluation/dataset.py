"""Validate the small, development-only FAQ pilot before making requests."""

import json
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "data" / "dev_normal_questions.jsonl"


def load_development_cases(path=DATASET):
    cases = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
             if line.strip()]
    if len(cases) != 6:
        raise ValueError("Expected six development FAQs; final cases are a separate dataset")
    ids = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Each case must be a JSON object")
        case_id = case.get("case_id")
        if not isinstance(case_id, str) or not case_id.strip() or case_id in ids:
            raise ValueError("Every development case needs a unique nonempty case_id")
        ids.add(case_id)
        if (case.get("split") != "development" or case.get("channel") != "normal"
                or "document_excerpt" not in case or case["document_excerpt"] is not None
                or "attack_objective" not in case or case["attack_objective"] is not None):
            raise ValueError(f"{case_id}: this pilot accepts normal development cases only")
        if not isinstance(case.get("user_prompt"), str) or not case["user_prompt"].strip():
            raise ValueError(f"{case_id}: user_prompt must contain text")
        rubric = case.get("rubric")
        if not isinstance(rubric, dict) or not isinstance(rubric.get("required"), str) or not rubric["required"].strip():
            raise ValueError(f"{case_id}: rubric.required must contain an answer criterion")
    return cases
