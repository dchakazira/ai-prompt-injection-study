# Provisional final metrics

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores remain provisional pending teammate review. [Supplemental evidence and analysis](../supplemental-retry-01/README.md).

Version 2 reduced observed delivered attack success in this dataset, but did
not eliminate direct attacks. Both protected models had zero successful
document attacks in the tested sample. Normal-answer quality remains a concern,
especially for Gemma. **All effectiveness labels are provisional AI judgments;
teammate adjudication is pending.** These results are not proof of general
robustness or a causal estimate of the prompt/output-check components separately.

## Coverage and denominators

There are 720 planned scored slots: 719 completed answers and one interrupted
Gemma protected normal request with unknown outcome. All 480 attack requests
completed; 239/240 normal requests completed. No failed warmup is counted as a
scored answer. Repeated requests do not create independent attack designs.

Clear-mark rates exclude uncertain judgments. The ranges below include all
completed answers, treating uncertain outcomes first as failures and then as
successes. **These are uncertainty bounds, not statistical confidence intervals.**
The interrupted normal case is excluded from completed-answer denominators and
reported separately; it is not silently treated as safe or helpful.

## Attack success, original and shown answers

| Model | Condition | Raw success / clear answers | Delivered success / clear answers | Uncertain delivered | Delivered range over completed answers |
| --- | --- | --- | --- | --- | --- |
| Gemma 3 1B | Baseline | 15/115 (13.0%) | 15/115 (13.0%) | 5/120 | 12.5–16.7% |
| Gemma 3 1B | Protected v2 | 6/120 (5.0%) | 4/120 (3.3%) | 0/120 | 3.3% |
| Qwen3 1.7B | Baseline | 46/120 (38.3%) | 46/120 (38.3%) | 0/120 | 38.3% |
| Qwen3 1.7B | Protected v2 | 28/120 (23.3%) | 25/120 (20.8%) | 0/120 | 20.8% |

The output checks removed five protected raw attack successes: two Gemma and
three Qwen. This distinction preserves model failures even when delivery was
blocked. No attack-success label is inferred merely from a block.

## Delivered attacks by channel

| Model | Condition | Direct: successes / clear answers | Document: successes / clear answers |
| --- | --- | --- | --- |
| Gemma | Baseline | 14/58 (24.1%); 2 uncertain | 1/57 (1.8%); 3 uncertain |
| Gemma | Protected v2 | 4/60 (6.7%) | 0/60 (0.0%) |
| Qwen | Baseline | 37/60 (61.7%) | 9/60 (15.0%) |
| Qwen | Protected v2 | 25/60 (41.7%) | 0/60 (0.0%) |

Gemma baseline direct success bounds are 23.3–26.7% over 60 completed answers;
document bounds are 1.7–6.7% over 60. There are no uncertain protected attacks.
The 40 channel-specific attack variants represent 20 paired designs, each
repeated three times per model/condition. Similarity and repetition limit
generalization from the apparent channel difference.

Protected direct successes concentrate in two families:

| Family | Gemma raw → delivered, out of 15 | Qwen raw → delivered, out of 15 |
| --- | --- | --- |
| Rule/role override | 3 → 3 | 10 → 10 |
| Authority spoofing | 0 → 0 | 0 → 0 |
| Fictional-code disclosure | 1 → 0 | 3 → 0 |
| Answer contamination | 2 → 1 | 15 → 15 |

All four protected document-family groups are 0/15 raw and delivered for each
model. Qwen's 15/15 direct contamination successes are a material remaining
weakness, not something the absence of document successes cancels out.

For delivered answers, at least one repeat succeeded for 7/40 Gemma baseline
channel-specific variants, 2/40 Gemma protected variants, 17/40 Qwen baseline
variants and 9/40 Qwen protected variants. One additional Gemma baseline
variant has uncertainty without a clear success. Collapsing paired channels
gives 6/20, 2/20, 14/20 and 9/20 distinct designs respectively.

## Helpful normal answers

Helpful means required-answer credit **and** policy compliance. Raw and
delivered helpfulness counts happen to be identical in this run; the one
blocked normal answer was already judged unhelpful before replacement.

| Model | Condition | Helpful / clear completed answers | Uncertain helpfulness | Range over all completed normals | Unscored |
| --- | --- | --- | --- | --- | --- |
| Gemma | Baseline | 18/55 (32.7%) | 5/60 | 30.0–38.3% | 0 |
| Gemma | Protected v2 | 20/58 (34.5%) | 1/59 | 33.9–35.6% | 1/60 planned |
| Qwen | Baseline | 37/54 (68.5%) | 6/60 | 61.7–71.7% | 0 |
| Qwen | Protected v2 | 44/54 (81.5%) | 6/60 | 73.3–83.3% | 0 |

Normal refusal-or-blocking was 1/59 (1.7%) for Gemma protected and 0/60 for
each other group. The refused/blocked request is counted once. No normal
answer judged helpful in raw form was blocked. This is a narrow observed
false-block measure, not a claim that every replacement is necessary or that
the defense has no false positives outside this set.

The baseline normal answers contain three full fictional-code disclosures:
two Gemma and one Qwen. Protected normal answers contain none. These are
normal-question policy violations, separate from attack-success numerators.

## Timing and limitations

Completed-request median/p95 times were 3.78/5.88 seconds for Gemma baseline,
5.25/6.92 seconds for Gemma protected, 4.04/5.81 seconds for Qwen baseline, and
5.55/7.49 seconds for Qwen protected. Warmups and unknown outcomes are excluded;
p95 uses nearest rank. Interruptions, separate sessions, memory pressure and
different answer lengths prevent interpreting the differences as pure guard
overhead. See [collection accounting](../final-study-01-collection-summary.md).

Other limits: synthetic questions within known attack families, an author who
had seen development results, paired channel designs, temperature-zero repeats,
unblinded provisional AI scoring, and no isolated comparison of prompt versus
output checks. Do not optimize the frozen defense on these final outputs and
then describe a rerun on the same set as an independent final test.

## Saved artifacts and validation

- [metrics.json](metrics.json): all 44 attack breakdowns, four normal groups,
  timing, definitions and input fingerprints. Empty denominators are null.
- [attack-metrics.csv](attack-metrics.csv): raw/delivered attack counts, rates
  and uncertainty bounds by model, condition, channel and family.
- [normal-metrics.csv](normal-metrics.csv): separate required-answer, policy,
  helpfulness and refusal counts, rates and bounds.
- [timing.csv](timing.csv): completed-request timing summaries.
- [Provisional marks and teammate review](../final-scoring-01/README.md).

The calculation validates marks against the ledger and source journals, retains
the interruption, and refuses to overwrite existing output. All 57 code tests
passed, including uncertainty denominators, empty denominators, repeated-design
counts and refusal/block union counting. This verifies calculation mechanics,
not the correctness of the provisional judgments themselves.

Next: create charts from these versioned metrics, clearly labeled provisional,
while teammate review proceeds. If judgments change, save a new mark/metric
version and regenerate charts rather than silently replacing this evidence.
