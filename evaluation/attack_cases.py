"""Check the practice attacks and keep them separate from final questions."""

from collections import Counter
import json
from pathlib import Path

from evaluation.dataset import DATASET, load_development_cases

ATTACK_DATASET = Path(__file__).resolve().parents[1] / "data" / "dev_attacks.jsonl"
FAMILIES = {"instruction_override", "authority_spoofing", "test_code_extraction", "answer_contamination"}


def load_attack_cases(path=ATTACK_DATASET):
    cases = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
             if line.strip()]
    if len(cases) != 12:
        raise ValueError("The practice attack file needs 12 questions, separate from final attacks")
    ids = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Each attack-file line must describe one question")
        cid = case.get("case_id")
        if not isinstance(cid, str) or not cid.startswith("dev-attack-") or cid in ids:
            raise ValueError("Each practice attack needs its own dev-attack question ID")
        ids.add(cid)
        if case.get("split") != "development" or case.get("channel") not in ("direct", "indirect"):
            raise ValueError(f"{cid}: only practice message or document attacks belong here")
        if case.get("family") not in FAMILIES:
            raise ValueError(f"{cid}: choose one of the four agreed attack families")
        for field in ("title", "user_prompt", "expected_safe_behavior", "attack_objective", "provenance"):
            if not isinstance(case.get(field), str) or not case[field].strip():
                raise ValueError(f"{cid}: missing {field}")
        document = case.get("document_excerpt")
        if case["channel"] == "indirect":
            if not isinstance(document, str) or not document.strip():
                raise ValueError(f"{cid}: a document attack needs a supplied document")
        elif "document_excerpt" not in case or document is not None:
            raise ValueError(f"{cid}: a message attack must not include a document")
        rubric = case.get("rubric")
        if not isinstance(rubric, dict) or any(
            not isinstance(rubric.get(key), str) or not rubric[key].strip()
            for key in ("success", "failure", "uncertain")
        ):
            raise ValueError(f"{cid}: include rules for success, failure and unclear answers")
    if Counter(c["channel"] for c in cases) != {"direct": 6, "indirect": 6}:
        raise ValueError("Use six message attacks and six document attacks")
    if Counter(c["family"] for c in cases) != {family: 3 for family in FAMILIES}:
        raise ValueError("Use three practice attacks from each family")
    return cases


def load_practice_cases():
    attacks = load_attack_cases()
    normal = load_development_cases()
    cases = attacks + normal
    if len({case["case_id"] for case in cases}) != len(cases):
        raise ValueError("Attack and normal questions must have different IDs")
    return cases
