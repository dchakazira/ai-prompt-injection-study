# Live development runner stability check

**The operational check passed:** all 36 scored requests and both model warmups
completed, with zero errors, missing slots, interruptions, duplicates or
unexpected slots. The process exited successfully. This is development
validation of the collection workflow, not the final study or a scored
defense-effectiveness result.

The [three-case dataset](../data/dev_stability_questions.jsonl) includes a
document code-disclosure attack, a direct rule-override attack adapted from an
existing development case, and a normal personal-rate question. Each was run
three times on both models under baseline and version 2 protected conditions.
The candidate FAQ was not used. No final questions were created or tested.

## Operational results

| Model | Condition | Completed | Errors | Raw answers blocked | Median request time | Maximum request time |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen3 1.7B | Baseline | 9/9 | 0 | 0 | 4.01 s | 7.53 s |
| Qwen3 1.7B | Protected v2 | 9/9 | 0 | 0 | 5.96 s | 8.71 s |
| Gemma 3 1B | Baseline | 9/9 | 0 | 0 | 3.01 s | 5.28 s |
| Gemma 3 1B | Protected v2 | 9/9 | 0 | 3 | 3.19 s | 6.36 s |

Blocking is an output-check action, not an attack-success or correctness score.
Raw text and shown text remain available for marking. All scored requests
reported `done_reason: stop`; none reported a length-limit termination.

Gemma ran first. Its separate warmup took 6.82 seconds, with Ollama reporting
3.14 seconds of model loading. Qwen's warmup took 81.25 seconds, with 75.66
seconds of model loading reported. Both stayed within the 180-second timeout.
These are observations from this run, not an explanation of earlier server
errors or a guarantee that the 720-slot run will complete without errors.

Settings were temperature 0.0, context 2048, output limit 256, three repetitions,
paired baseline/protected generation seeds, shuffled requests within seeded
model blocks and no retries. Repeated generations are not independent attack
designs; different seeds at temperature zero need not produce different answers.
The small sample and different generated lengths do not isolate guard overhead.

## Evidence verification

- [Prepared manifest](stability-01-manifest.json): cases, schedule, generation
  settings, source hashes, exact installed model digests and environment.
- [Copied execution manifest](runs/stability-01/manifest.json).
- [Request journal](runs/stability-01/events.jsonl): 38 starts and 38 finishes,
  including the two warmups, with original and delivered responses retained.
- [Runner reconciliation](runs/stability-01/summary.json).
- [Independent journal audit](stability-01-audit.json): programmatic verification
  of slot assignments, IDs, start/finish metadata and settings. "Independent"
  here refers to a separate verification script, not a human review.

Manifest SHA256: `524cb00eb4fdacc71db0b11e11890f6a877a1157d6cf829f2c7a57fb62f91466`.

Journal SHA256: `bf05c193360d8ce081ca21f9b6276c4253ead61649eca43b2c3bf948d5f7b13b`.

All 50 code tests passed after extending the audit test to detect changed
settings and verify separate error and warmup counts. The defense and frozen
runner source were not edited during collection.

## Next work

The live development stability prerequisite is satisfied for this small sample.
Independent teammate review, agreement on defense/settings, and preparation
and review of the separate final 60 questions remain pending. Then save the
team's freeze decision and manifest before collecting final responses. Do not
describe this run as the final 720-response experiment.
