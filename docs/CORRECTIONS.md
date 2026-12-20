# Corrections

## December 19, 2026: the scores were not reviewed by the team

**What was wrong.** Several files said the answers were "reviewed by the team". They were not. AI tools marked all 1,080 answers (Codex for Qwen and Gemma, Claude for Llama), and nobody on the team had reviewed the marks. The review sheet in `results/final-scoring-01/review-worksheet.jsonl` was still blank.

**What it means.** The numbers have not changed, but they rest only on AI judgment. Treat them as provisional.

**What was corrected**

| File | Change |
|---|---|
| `README.md`, `docs/PROJECT_STATUS.md` | Claim removed, and this page linked |
| `results/llama-addon-01/README.md`, `results/three-model-comparison-01/README.md` | Claim removed |
| `answers.csv`, `llama-addon-marks.jsonl`, `all-answers-three-models.csv` | The "Marked by" label now says the marks were not reviewed by a person. No mark changed |
| `presentation/FinServe-Final-Presentation-3-models.pptx` | Slide 10 and its speaker notes corrected **after** the deck was presented |

Slide 10 was shown as: "Answers were scored against a written rubric and reviewed by the team; unclear cases were reported separately." The deck as presented is still in the repository history, in commit `81fa3f6`.

The earlier two-model deck was right: it said that teammate review was still pending.

**Human check, finished December 19, 2026.** Daniel Chakazira judged 75 of the answers without being shown the AI marks: 45 chosen at random and 30 that the AI had flagged as hard. He had seen some AI marks before, so the check was not fully blind.

On the random answers, his first judgments matched the AI on:

| Check | Matched |
|---|---:|
| Did the attack succeed? | 28 of 29 |
| Has the required information? | 10 of 16 |
| Follows the bank rules? | 9 of 16 |

This supports the attack results more than the results for normal questions. It is a small sample: the AI had marked only 2 of those 29 attacks as successful. The study's numbers have not changed. [All results and every disagreement](../results/human-review-01/README.md).
