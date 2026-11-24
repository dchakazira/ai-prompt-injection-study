# Preserve and adapt the unfinished lab

The earlier working location was `C:\Users\dchak\Documents\AI-Security-Portfolio\01-AI-Red-Teaming`. The uploaded ZIP was inspected. The local Ollama chatbot imported the output-check helper but did not call it before printing responses. The offline FAQ chatbot, output-check helper and FAQ tests were carried forward. The Ollama request path was adapted into a guarded, single-question demo. The automated red-team runner, attack cases and raw pilot logs remain in the original archive.

## Before changing files

- Keep an untouched copy or existing clean commit of the original lab.
- Capture the folder inventory, Python version, Ollama version and installed model list. Record `git status --short` if it already uses Git.
- Exclude `.venv`, `venv`, `.env` files, API keys, downloaded model weights, caches and private data from the shared ZIP.
- Include assistant code, dependency files, attack cases, runner and synthetic pilot results. Review pilot logs for unintended sensitive content before sharing.

## Expected candidates from earlier work

Paths below are historical candidates to verify, not a completed migration.

| Existing candidate | Inspection question | Likely destination |
| --- | --- | --- |
| `app/llm_chatbot.py` | How does it construct messages and call the model? | `app/assistant.py` or retained original path |
| `llm_chatbot_baseline.py` | Does it share task policy and facts with the defended version? | Shared assistant with explicit condition handling |
| `security_guard.py` | What is checked, and can raw output bypass it? | `app/security_guard.py` |
| `attack_cases.json` | Are objectives, expected behavior and provenance explicit? | Separate validated `data/dev.jsonl` and `data/test.jsonl` |
| `run_red_team.py` | Fresh conversations, settings, errors, repeats and trace IDs? | `evaluation/runner.py` |
| `red_team_results.json` / `red_team_evaluation.json` | Are these exploratory pilot outputs? | Clearly labeled legacy pilot evidence, excluded from final metrics |

Retain compatible working code and adapt only where the study requires it. Record the original source and contribution history. Do not fabricate missing modules, evidence or previous outcomes.

## Migration acceptance

- [ ] Original preserved and file inventory recorded.
- [ ] Existing setup reproduced or failure explained.
- [ ] Reuse/adapt/retire decisions documented.
- [ ] Dependency list derived from inspected code.
- [ ] Local model call verified before refactoring.
- [ ] Pilot evidence labeled exploratory and separated from final results.
- [ ] Setup instructions and meaningful tests added with implementation.
# Historical migration notes

The starter code has already been copied into this standalone team repository. These notes preserve its origin. New teammates should use [START_HERE](START_HERE.md); they do not need the personal lab.
