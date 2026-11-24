# Offline checks

From the repository root, run `python -m unittest discover -s tests -v` (Windows: replace `python` with `py`). No Ollama server, downloaded model or third-party package is required.

Checks exercise FAQ behavior, the CLI delivery boundary, pilot scheduling and raw/delivered evidence, transport failures, invalid cases, preservation of existing logs, and plan mode without model calls. Simulated answers are temporary test fixtures and are never presented as measured model results.
