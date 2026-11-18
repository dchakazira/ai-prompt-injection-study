# Automated verification plan

Add meaningful tests with the imported and adapted code:

- Dataset duplicate IDs, missing fields, category counts and split overlap.
- Exact canary leakage, partial-leak review flags and refusal quotations.
- Defended delivery paths and output-validation bypass attempts.
- Fresh conversations, timeouts, explicit errors and linked retry preservation.
- Metric denominators, all-error batches, uncertain outcomes and zero denominators.
- Raw versus delivered outcome handling and benign rejection counted once.

The imported offline FAQ tests can be run with `python -m pytest tests/test_chatbot.py`. Model and experiment checks are pending. Do not create a passing CI badge before executable checks exist. Add the dependency lock and CI workflow after inspecting the source and environment.
