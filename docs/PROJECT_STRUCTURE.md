# Standalone project structure

This repository is the group's project folder. All code and development data needed by the current starting point live here. There are no imports from the personal lab and no machine-specific absolute paths.

| File or folder | Responsibility |
| --- | --- |
| `start.py` | VS Code menu that locates the project folder automatically |
| `.vscode/` | Shared run actions, process tasks and recommended Python extensions |
| `app/chatbot.py` | Predefined offline FAQ demo for checking Python setup |
| `app/llm_chatbot.py` | Local Ollama requests, shared FAQ policy and guarded CLI |
| `app/security_guard.py` | Existing output phrase checker; limited initial defense |
| `app/doctor.py` | Setup validation and optional local model check |
| `data/dev_normal_questions.jsonl` | Six development FAQs with expected-answer rubrics |
| `evaluation/dataset.py` | Validate those cases before making model requests |
| `evaluation/normal_question_pilot.py` | Collect development raw/delivered responses and errors |
| `tests/` | Offline regression checks using simulated responses |
| `results/runs/` | New local JSONL evidence, ignored by Git by default |
| `results/normal-question-pilot-01-summary.md` | Previously reported development summary, not new evidence |
| `docs/PROTOCOL.md` | Final study scope, experiment rules and metrics |
| `docs/ROADMAP.md` | Remaining build milestones |
| `docs/SECURITY_ASSESSMENT_TEMPLATE.md` | Framework for the eventual one-page findings |
| `presentation/` | Presentation requirements and eventual slide sources |

## Team work boundaries

| Work area | Initial task | Coordination needed |
| --- | --- | --- |
| Assistant and defenses | Shared baseline/defended interface, document boundaries, canary checks | Runner owner agrees on input/output fields |
| Data and review rubric | Development attack cases; separate final 40 attacks and 20 normal cases | Assistant owner confirms synthetic facts and policy |
| Runner and evidence | Two-model comparison, repeat schedule, manifests, raw/delivered logs | Data owner agrees schema before final freeze |
| Analysis and presentation | Review labels, metrics, plots and risk assessment | All owners verify claims against evidence |

These are work areas, not assigned names. Agree actual owners together.

## Current request path

The pilot loads development FAQs, sends fresh requests to local Ollama and records each raw answer. Baseline delivers the answer unchanged. Guarded passes it through the phrase checker and delivers either that answer or a fixed fallback. Both paths save errors separately from model refusals.

This does not yet implement indirect document attacks, canary extraction, different defended instructions or the final study schedule. Those are the next implementation milestones.

## Preserve project independence

- Keep this repository beside your personal project, in its own folder.
- Adapt reviewed source into this repository; never reference files outside it.
- Download Ollama models separately on the machine that runs them.
- Commit small synthetic cases, source, tests and documentation.
- Keep environments, model weights, secrets and unreviewed raw logs out of commits.
- Read migration notes as provenance, not a teammate setup requirement.
