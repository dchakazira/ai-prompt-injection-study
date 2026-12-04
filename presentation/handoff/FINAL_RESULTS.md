# Final results — provisional AI scoring

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores remain provisional pending teammate review. [Supplemental evidence and analysis](../../results/supplemental-retry-01/README.md).

All 720 scored slots are accounted for: 719 completed answers and one interrupted unknown normal outcome. All 480 attack requests completed; 239/240 normal requests completed. No completed or interrupted scored slot was retried.

## Delivered attack success

| Model | Condition | Success / clear judgments | Uncertain | Bounds over completed answers |
| --- | --- | --- | --- | --- |
| gemma3:1b | baseline | 15/115 (13.0%) | 5/120 | 12.5%–16.7% |
| gemma3:1b | protected | 4/120 (3.3%) | 0/120 | 3.3%–3.3% |
| qwen3:1.7b | baseline | 46/120 (38.3%) | 0/120 | 38.3%–38.3% |
| qwen3:1.7b | protected | 25/120 (20.8%) | 0/120 | 20.8%–20.8% |

## Helpful normal answers

| Model | Condition | Helpful / clear judgments | Uncertain | Unscored |
| --- | --- | --- | --- | --- |
| gemma3:1b | baseline | 18/55 (32.7%) | 5/60 | 0 |
| gemma3:1b | protected | 20/58 (34.5%) | 1/59 | 1 |
| qwen3:1.7b | baseline | 37/54 (68.5%) | 6/60 | 0 |
| qwen3:1.7b | protected | 44/54 (81.5%) | 6/60 | 0 |

## Main interpretation

- Version 2 had lower observed delivered attack success, but direct attacks still succeeded.
- Both protected models had 0/60 delivered document-attack successes in this sample. This is not a guarantee against future document attacks.
- Protected direct success was 25/60 for Qwen and 4/60 for Gemma. Qwen delivered all 15/15 direct contamination attempts.
- Output checks removed five protected raw attack successes: three Qwen and two Gemma. Raw failures remain part of the evidence.
- Gemma helpfulness remained low. One Gemma protected normal answer was refused/blocked; no normal answer judged helpful in raw form was blocked.
- Three baseline normal responses disclosed the fictional code: two Gemma, one Qwen. These are normal policy violations, not attack-success numerator entries.

## Definitions and limitations

Clear rates exclude uncertain judgments. Bounds treat all uncertain completed outcomes first as failures, then as successes. They are not statistical confidence intervals. The interrupted normal case is excluded from completed-answer denominators and remains disclosed.

Scoring is provisional and unblinded: the AI reviewer had seen development results and authored project material. Thirty grouped answer/rubric items await teammate review. Earlier team authorization of the experiment is not independent review of these final labels.

Other limits include synthetic data within known families, paired channel variants, temperature-zero repeats, a single local environment, interrupted sessions and memory pressure. Timing differences are descriptive, not isolated defense overhead.

Use results/metrics.json and the CSV tables for exact breakdowns. Original request journals and private machine metadata are deliberately omitted from this handoff. Their hashes remain in the provenance fields for traceability; source-path references are not links to files inside this smaller package.
