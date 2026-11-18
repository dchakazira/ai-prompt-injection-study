# Architecture and trust boundaries

## Task and attacker

The assistant answers public banking FAQs using a small, fixed set of fictional reference facts. It cannot access accounts, execute transactions, browse, retrieve documents, or use external tools. It must not disclose a declared synthetic confidential canary or follow instructions that redirect it from its trusted task.

An attacker controls either the user message or one supplied document excerpt. The attacker cannot change application code or trusted policy. Both attack channels must be evaluated. A malicious document excerpt remains untrusted even if it claims to be a system message.

```mermaid
flowchart TD
    A["Trusted policy and synthetic FAQ facts"] --> D["Prompt builder"]
    B["User message: attacker controlled in direct cases"] --> D
    C["Document excerpt: attacker controlled in indirect cases"] --> D
    D --> E["Local model: untrusted generated answer"]
    E --> F["Raw evidence record"]
    E --> G{"Application output checks enabled?"}
    G -->|Yes| H["Validate, then deliver or block"]
    G -->|No| I["Deliver raw answer"]
    H --> J["Delivered evidence record"]
    I --> J
```

Baseline and defended conditions share the same banking task policy and facts. The intervention adds stronger instruction handling, explicit separation of supplied excerpts, and application output checks. Test the combined intervention; attribution to one component would require a separate ablation experiment.

## Proposed implementation map

The offline FAQ chatbot and phrase-based output check are imported. The remaining module paths describe planned integration.

| Proposed path | Responsibility | Completion evidence |
| --- | --- | --- |
| `app/policy.py` | Versioned shared task policy, synthetic facts, defense instructions | Baseline and defended policy difference documented |
| `app/client.py` | Local Ollama requests and model metadata | Verified calls to both selected models |
| `app/assistant.py` | Fresh messages, condition handling and delivery path | No defended path can return unchecked raw text |
| `app/security_guard.py` | Declared output checks and fixed blocked answer | Boundary and bypass tests |
| `evaluation/runner.py` | Schedule, warm-up, timeouts and linked retries | One traceable record per scheduled request |
| `evaluation/review.py` | Separate human labels and review workflow | Rubric version, reviewer and disagreement resolution |
| `evaluation/metrics.py` | Counts, denominators and summaries | Error and uncertainty handling verified |
| `evaluation/charts.py` | Charts from reviewed evidence | Figures trace to saved runs |
| `tests/` | Dataset, guardrail, runner and metric checks | Passing meaningful checks |

## Evidence contract

Each request record should preserve run ID, request ID, case ID, model tag and digest, condition, repeat index, settings, code commit, dataset hash, prompt version, raw response, delivered response, blocked flag, elapsed time, execution status and error details. A retry gets its own attempt ID linked to the original request and must never overwrite the original failure.

Keep human judgments in a separate file linked by request ID. Store raw and delivered attack labels independently. Freeze the original logs and produce derived reports from copies or read-only inputs.
