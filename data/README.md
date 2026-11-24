# Study cases

`dev_benign.jsonl` contains six development-only banking questions with IDs, prompts and explicit review criteria. Run `python -m evaluation.benign_pilot --plan` to validate them.

These six are practice cases, not the final 20 benign questions. Development attacks and the separate final 40 attacks plus 20 benign cases remain to build according to `docs/PROTOCOL.md`. Keep final cases out of defense tuning.
