# Questions and marking rules

`dev_normal_questions.jsonl` contains six normal practice questions. Each line describes one question, its ID and what a correct answer should include.

Choose menu option **3** to check this file and see the practice plan. A person uses the marking rules to review answers after a real run.

These are practice questions, not the final 20 normal questions. Development
document attacks are in `dev_document_questions.jsonl`. A separate
`final_study_draft.jsonl` now contains 40 attack cases and 20 normal questions;
it is untested and pending team review. Keep final questions out of protection
development. See the [final-dataset review guide](../docs/FINAL_DATASET_REVIEW.md).

See [WORD_GUIDE](../docs/WORD_GUIDE.md) for file labels and [PROTOCOL](../docs/PROTOCOL.md) for the test rules.
# Additional routing development controls

`dev_routing_questions.jsonl` contains 24 synthetic routing stress cases authored
by Codex on December 2, 2026, with knowledge of the existing router. They cover
paraphrases, mixed topics, negation, quoted words, unsupported requests and
direct hostile instructions. Expected topic sets and rationales are provisional
and need independent review. This file is for `evaluation.routing_audit`, not
the document pilot or final study. No examples were taken from final questions.

`dev_stability_questions.jsonl` contains three development cases for a live
runner check: the existing document code-disclosure case, the existing normal
personal-rate question, and a direct-message adaptation of the development
rule-override attack. The study runner schedules 36 scored requests plus two
warmups. This small set tests the execution workflow, not final effectiveness.

