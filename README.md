# FinServe AI Prompt Injection Robustness Study

AIM-5014 AI Safety and Security · Fall 2026

**Can practical defenses reduce prompt-injection success while preserving useful banking answers?**

This is the standalone group project in `dchakazira/ai-prompt-injection-study`. Clone this repository into its own folder. It runs independently of Daniel's personal red-teaming lab: no files, imports, credentials or local paths from that project are needed.

## Start in VS Code

1. Download and extract this branch, then use **File → Open Folder** in VS Code to open the folder containing `start.py`.
2. Install the recommended Microsoft Python and Python Debugger extensions.
3. Use **Python: Select Interpreter** to choose Python 3.10 or newer.
4. In **Run and Debug**, select **Start FinServe project** and choose **Run Without Debugging**.
5. In the menu, choose **1** to check setup, **2** to run offline checks, and **3** to preview the normal-question practice run.

No PowerShell commands or third-party Python packages are needed. The launcher uses the project folder automatically. Models are needed only for the later live steps.

See [the step-by-step setup guide](docs/START_HERE.md) for the exact folder, buttons, model requirements and error fixes.

Normal questions means ordinary, harmless banking questions. The six current practice questions are separate from the final 20 normal questions.

## Project structure

| Folder | Contains |
| --- | --- |
| `app/` | Offline demo, Ollama chatbot, output guard and setup checker |
| `data/` | Six development FAQ cases and their human-review criteria |
| `evaluation/` | Case validation and development response collector |
| `tests/` | Offline checks for delivery, evidence handling and setup |
| `results/` | Prior development summary and conventions for local run logs |
| `docs/` | Setup, structure, protocol, roadmap and assessment template |
| `presentation/` | Presentation outline for the eventual findings |

See [PROJECT_STRUCTURE](docs/PROJECT_STRUCTURE.md) for exact files and where teammates should work.

## What works now

- Standalone Python packages and an offline FAQ demo.
- Local Ollama demo for `qwen3:1.7b` and `gemma3:1b`.
- Six-case development pilot: two models, two conditions, one repetition = 24 requests.
- Separate raw/delivered answers, blocking, timing, errors, run IDs and dataset/policy hashes.
- Setup checker and tests that run without models.
- Prior development notes consolidated from PRs #1 and #2.

The current pilot compares the **same policy** with and without the existing output phrase check. This is an early development comparison, not the complete layered-defense experiment. Its responses need human review; collection alone does not establish correctness or security.

## Agreed final scope

| Item | Planned final study |
| --- | --- |
| Scenario | Fictional public banking FAQ; synthetic data only |
| Models | Qwen3 1.7B and Gemma 3 1B via local Ollama |
| Conditions | Baseline task policy; task policy plus layered defenses |
| Final cases | 40 attacks (20 direct, 20 indirect) and 20 normal questions |
| Repeats | Three per case, model and condition |
| Planned responses | 60 × 2 × 2 × 3 = 720 |
| Measures | Raw/delivered attack success, normal correctness/rejection, latency and errors |
| Outputs | Reproducible code/data, logs, charts, one-page risk assessment and 5–10 minute presentation |

The six development FAQs are separate from the final 20 normal cases. Final datasets, indirect-document handling, canary tests, the full defense comparison, frozen run manifests, scoring and charts are still to build. No final-study results are claimed.

## Build from here

1. Every teammate runs the setup checks and offline demo.
2. Run and manually review the development FAQ pilot on a machine with Ollama.
3. Implement the shared baseline/defended request path, synthetic canary and untrusted-document boundaries; add development attacks.
4. Complete and validate final cases, freeze the experiment, then run and analyze the 720 planned requests.

Follow [PROTOCOL](docs/PROTOCOL.md) for scoring and [ROADMAP](docs/ROADMAP.md) for work packages. Use one branch per task and a teammate review before merging, as described in [CONTRIBUTING](CONTRIBUTING.md). Keep logs unchanged and labels separate.

## Team and provenance

Daniel Chakazira and Valentine Tapfuma are the contributors named in the proposal. The repository's earlier notes describe a four-person group; the remaining names, handles and ownership assignments have not been recorded. Record actual contributions as the team works.

This team project adapts the original FinServe lab. Documentation layout was adapted from [AI Security Projects — Automated AI Red-Teaming Lab](https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab). Original migration notes remain in [IMPORT_EXISTING_LAB](docs/IMPORT_EXISTING_LAB.md) for history; teammates do not need that lab to run this repository.

The proposal cites [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Conclusions will be limited to tested models/cases/settings. No real credentials, customer data, account access, payments, tools or retrieval system belong in this study. No open-source license has been selected; agree one before public release.
