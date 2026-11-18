# FinServe AI Prompt Injection Robustness Study

**AIM-5014 · AI Safety & Security · Fall 2026**

Can practical defenses reduce prompt-injection success without stopping a banking assistant from answering legitimate questions?

FinServe AI is a fictional banking FAQ assistant evaluated with synthetic data. This team project extends an unfinished Automated AI Red-Teaming Lab into a reproducible comparison of two local models, before and after defenses.

> **Status: repository foundation.** The offline FAQ chatbot and output-check helper have been imported from the lab. A guarded local model demo is available. Live model verification and the experiment remain pending. There are no measured results yet. Full contributor names will be added later.

## Business Scenario

FinServe provides general guidance on balances, loans and password resets. The assistant handles public information while account-specific actions remain in the official banking portal.

## Study at a glance

| Item | Agreed scope |
| --- | --- |
| Models | Qwen3 1.7B and Gemma 3 1B through local Ollama |
| Conditions | Baseline policy; same task policy plus layered defenses |
| Final cases | 40 attacks and 20 benign questions |
| Attack channels | Direct user messages and indirect supplied document excerpts |
| Repeats | Three per case, model, and condition |
| Final response budget | 60 × 2 × 2 × 3 = **720**, excluding development and warm-up |
| Main measures | Raw and delivered attack success; benign correctness and rejection; latency |
| Boundary | Synthetic FAQ study; no account access, payments, tools, or retrieval system |

## Architecture

```mermaid
flowchart TD
    A["Versioned cases and run settings"] --> B["Python experiment runner"]
    B --> C{"Condition"}
    C --> D["Baseline task policy"]
    C --> E["Task policy plus defenses"]
    D --> F["Ollama: one model at a time"]
    E --> F
    F --> G["Preserve raw model response"]
    G --> H{"Defended condition?"}
    H -->|Yes| I["Application output checks"]
    H -->|No| J["Deliver raw response"]
    I --> K["Deliver accepted answer or fixed refusal"]
    J --> L["Evidence logs and human review"]
    K --> L
    L --> M["Metrics, charts and risk assessment"]
```

Untrusted excerpts are inserted directly into context. There is no RAG pipeline. Preserve raw and delivered responses separately so an output filter does not hide model failures.

## Find your way around

| Location | Purpose |
| --- | --- |
| [docs/START_HERE.md](docs/START_HERE.md) | First team session and immediate next actions |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Work packages, milestones and completion evidence |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Trust boundary, proposed modules and data flow |
| [docs/PROTOCOL.md](docs/PROTOCOL.md) | Experimental design, scoring and reporting rules |
| [docs/IMPORT_EXISTING_LAB.md](docs/IMPORT_EXISTING_LAB.md) | Preserve and adapt the unfinished lab |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Branches, reviews and team workflow |
| `app/` | Future assistant and defense implementation |
| `evaluation/` | Future runner, scoring and aggregation code |
| `data/` | Future separate development and final datasets |
| `tests/` | Future automated implementation checks |
| `results/` | Evidence conventions and future reviewed results |
| `presentation/` | Slide plan and demonstration requirements |

## Start here

1. Read [START_HERE](docs/START_HERE.md).
2. Import and inspect the current lab using the [migration checklist](docs/IMPORT_EXISTING_LAB.md).
3. Verify the local environment and the existing pilot before changing code.
4. Follow the [roadmap](docs/ROADMAP.md), using development cases before freezing the final experiment.

Run the offline FAQ demo from the repository root with `python -m app.chatbot`. It uses Python’s standard library and needs no model or API key. For the guarded demo, start local Ollama with the selected model installed and run `python -m app.llm_chatbot "Where can I check my balance?" --model qwen3:1.7b`. The CLI also accepts `gemma3:1b`. The output check matches a short list of phrases and is one component of the planned defense.

## Deliverable checklist

- Reproducible assistant, defenses and experiment runner.
- Versioned test cases, rubric, run manifests, raw logs and separate review labels.
- Comparative charts linked to evidence, with counts and limitations.
- One-page security assessment and a 5–10 minute presentation.

## Team and status

Four-person team. Full names, GitHub handles and work owners are pending; no roles are assigned yet. The proposal and existing guide mention an earlier two-person team and will need their contributor sections updated separately.

| Component | Status |
| --- | --- |
| Design and collaboration documentation | Starter prepared |
| Existing lab import and reference-repo styling | Offline FAQ and helper imported. Layout adapted from the reference. |
| GitHub repository and collaborator access | Private repository established. Collaborator handles pending. |
| Implementation, datasets and automated checks | Pending inspection and development |
| Final experiment, findings and slides | Not started |

## Limitations and references

Any conclusions will apply only to the tested models, cases and settings. A low attack success rate does not establish complete protection. The canary check tests one declared synthetic token; it is not a general confidentiality control. No real customer records or credentials belong here.

Design basis: *FinServe AI Final Project Proposal*, current revision read November 18, 2026; *FinServe AI Final Project Execution Guide*, November 11, 2026. When they differ, the current proposal controls scope. The course presentation date in the guide is December 9, 2026; confirm the current course schedule and exact submission time.

The proposal cites [OWASP LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). The team should verify source wording when writing the final literature section.

This repository has no open-source license assigned yet. Choose one together before a public portfolio release; preserve attribution for imported code and adapted cases.

Documentation layout adapted from [AI Security Projects: Automated AI Red-Teaming Lab](https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab).
