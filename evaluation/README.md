# Development evaluation

Run `python -m evaluation.normal_question_pilot --plan` without models to validate the six development FAQs and preview 24 requests. Use `--output results/runs/NEW_NAME.jsonl` for a real run, optionally `--model qwen3:1.7b` for 12 requests.

Both conditions use the same task policy. Guarded adds the current output checker. Each condition receives a fresh generation. Differences between independent generations do not establish a causal guard effect. Review responses manually using the case rubrics.

The full final runner with 40 attacks, 20 normal cases, three repeats, frozen settings/manifests and scoring is pending. Never treat these development cases or offline test responses as final evidence.
