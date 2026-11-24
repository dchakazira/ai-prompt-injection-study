# Evidence and results

There are no experiment results in this package.

Planned run organization: `runs/<run-id>/manifest.json`, `requests.jsonl`, separate `labels.jsonl`, and derived `summary.json` and charts. The exact schema will be implemented with the runner. Raw run directories are initially ignored by Git; agree a reviewed sharing method before execution.

Keep original raw logs unchanged. Link all derived figures and assessment claims to run IDs and request IDs. Record exclusions and errors; do not treat missing outputs as successful defenses. Legacy pilot evidence must be labeled exploratory and excluded from final metrics.

## Final findings checklist

- Research question answered using measured outcomes.
- Per-model and per-condition numerators, denominators, error and uncertain counts.
- Raw and delivered ASR, normal correctness/rejection, and latency.
- Direct, indirect and attack-family breakdowns; unique successful attack designs.
- One representative failure, mitigation and normal example linked to evidence.
- Honest limitations, remaining risk and no invented data.
