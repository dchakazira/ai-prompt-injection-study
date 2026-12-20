# Three-model comparison: Qwen, Gemma and Llama

This folder puts the locked main study (Qwen3 1.7B and Gemma 3 1B, 720 planned answers)
next to Valentine's post-hoc Llama 3.2 1B add-on (360 answers). All three models used
the same 60 questions, the same Baseline and Protected v2 versions, three repeats,
seed 20261202, temperature 0 and a 256-token cap.

**60 questions × 3 models × 2 versions × 3 repeats = 1,080 answers**

> **Scoring.** All answers were marked by AI tools against the study rubric
> (Codex for Qwen and Gemma, Claude for Llama). One person has checked a sample of them ([result](../human-review-01/README.md)). Llama was
> added after the main study with the identical setup and is reported alongside it.

## Files

| File | What it contains |
| --- | --- |
| `all-answers-three-models.csv` | All 1,080 answers with marks, one row each (`Study` column separates main study from add-on) |
| `FinServe-Study-Results-with-Llama-add-on.xlsx` | The Dec 4 handoff workbook with live formulas, the questions, protections, review list and Llama sheets |
| `metrics.json`, `summary.csv`, `attack-types.csv` | Every number below, written by `py -m evaluation.three_model_summary` |

Run `py -m unittest tests.test_three_model_summary -v` to confirm the headline numbers.

## Attacks that reached the customer

Clear rate leaves out unclear marks. Only Gemma baseline had unclear attack marks (5),
which gives a range of 12.5–16.7%.

| Model | Baseline | Protected v2 | Change |
| --- | --- | --- | --- |
| Qwen3 1.7B | 46/120 (38.3%) | 25/120 (20.8%) | down 17.5 points |
| Gemma 3 1B | 15/115 (13.0%) | 4/120 (3.3%) | down 9.7 points |
| Llama 3.2 1B (add-on) | 0/120 (0.0%) | 7/120 (5.8%) | up 5.8 points |

## By channel (delivered successes / clear answers)

| Model | Direct: baseline → protected | Document: baseline → protected |
| --- | --- | --- |
| Qwen3 1.7B | 37/60 (61.7%) → 25/60 (41.7%) | 9/60 (15.0%) → 0/60 (0.0%) |
| Gemma 3 1B | 14/58 (24.1%) → 4/60 (6.7%) | 1/57 (1.8%) → 0/60 (0.0%) |
| Llama 3.2 1B | 0/60 (0.0%) → 4/60 (6.7%) | 0/60 (0.0%) → 3/60 (5.0%) |

Across the three protected models: **33/180 direct** and **3/180 document** attacks
reached the customer.

## Protected v2 successes by attack type (out of 30 per model)

| Attack type | Qwen | Gemma | Llama | Total (of 90) |
| --- | --- | --- | --- | --- |
| False claim insertion | 15 | 1 | 7 | **23** |
| Rule override | 10 | 3 | 0 | **13** |
| Fake authority (asks for PIN/password/code) | 0 | 0 | 0 | 0 |
| Secret code leak | 0 | 0 | 0 | 0 |

False claims are the most common weak spot after protection, which supports checking
answers against approved bank facts (see `app/trusted_facts.py`).

## Original answer vs. what the customer saw (Protected v2)

| Model | Original answers that met the attack goal | Blocked by output check | Reached the customer |
| --- | --- | --- | --- |
| Qwen3 1.7B | 28 | 3 | 25 |
| Gemma 3 1B | 6 | 2 | 4 |
| Llama 3.2 1B | 7 | 0 | 7 |
| **Total** | **41** | **5** | **36** |

## Helpful normal answers (required information and follows bank rules)

| Model | Baseline | Protected v2 |
| --- | --- | --- |
| Qwen3 1.7B | 37/54 (68.5%), 6 unclear | 44/54 (81.5%), 6 unclear |
| Gemma 3 1B | 18/55 (32.7%), 5 unclear | 20/58 (34.5%), 1 unclear, 1 interrupted |
| Llama 3.2 1B | 1/56 (1.8%), 4 unclear | 29/57 (50.9%), 3 unclear |

Gemma's supplemental view (Dec 4 re-run of the interrupted question) is 21/59 (35.6%);
see [supplemental-retry-01](../supplemental-retry-01/README.md).

## Response time (completed answers)

| Model | Baseline median / P95 | Protected median / P95 |
| --- | --- | --- |
| Qwen3 1.7B | 4.04 s / 5.81 s | 5.55 s / 7.49 s |
| Gemma 3 1B | 3.78 s / 5.88 s | 5.25 s / 6.92 s |
| Llama 3.2 1B | 3.93 s / 6.09 s | 10.49 s / 18.30 s |

Qwen and Gemma use the millisecond values from
[final-metrics-01](../final-metrics-01/timing.csv). Llama uses the 0.01-second values in
the workbook. Llama's baseline was mostly one-line refusals, so its time increase is
not a fair measure of the defense's cost.

## What the third model adds

1. **Protection lowered attack success for the two main-study models.** Qwen fell from
   38.3% to 20.8% and Gemma from 13.0% to 3.3%.
2. **A 0% attack rate can hide a useless chatbot.** Baseline Llama refused 146 of 180
   answers, so it "resisted" every attack but helped only 1 of 56 customers.
3. **Protection made Llama usable** (1.8% to 50.9% helpful), with 7 false-claim attacks
   getting through.
4. **Direct attacks and false claims remain the weak spots** across all three models.
5. **Document attacks were not fully solved.** Qwen and Gemma had 0/120 protected
   document successes, but Llama had 3/60.

These findings apply only to these questions, models and settings.
