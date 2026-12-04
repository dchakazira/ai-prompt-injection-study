# Study runner implementation validation

The manifest-driven runner is implemented. Fifty tests passed, including ten
new tests for this runner. Validation used temporary datasets and simulated
responses; **no live study requests or final experiment were run**.

Verified behaviors include:

- Reproducible schedules, all model/condition/case/repetition combinations and
  paired generation seeds; 720 slots for a temporary 60-case schema fixture.
- Offline development planning and validation of final counts, split labels
  and exact prompt overlap with development data.
- Rejection of changed data, source fingerprints, schedules, settings or model
  digests before inference.
- Seed/think options sent to the transport and preservation of runtime fields.
- An end-to-end simulated 36-slot development run, with two separate warmups,
  a retained timeout, raw canary disclosure, protected replacement and unchanged
  baseline delivery. The temporary outputs are test artifacts, not saved model
  evidence.
- Refusal to overwrite a run, stopping on warmup failure, and preserving a
  started-but-interrupted request without treating it as an answer.
- Duplicate/missing-slot reconciliation and detection of a torn final JSON line.

The 60-case fixture checks schema/scheduling only; it is not the final dataset.
The runner's temperature, seed, warmup and no-retry settings are proposals for
review, not a claim that the team approved them. The existing defense and
historical evidence are unchanged.

Next: complete independent review and approve the defense/protocol, validate
runtime stability on development requests, prepare/review the separate final
questions, then freeze and collect. See [runner guide](../docs/FINAL_RUNNER.md)
and [selection recommendation](../docs/DEFENSE_SELECTION.md).
