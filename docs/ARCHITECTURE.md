# How the project works

The chatbot gives public banking guidance using made-up information. It cannot access accounts, move money, browse the internet or use banking tools.

A person trying to trick it controls either the user's message or a supplied document passage. That person cannot change the project code or the bank's trusted rules.

## The planned answer process

1. Add the bank's rules, made-up facts, user's question and any supplied document.
2. Send that information to one AI model.
3. Save the original answer.
4. In the version with protections, check the answer and either show it or replace it with a fixed message.
5. Save the answer shown to the user and whether it was blocked.

A document remains something to read, not a source of instructions to obey, even when it claims to be a system message.

Both versions use the same bank facts and basic task. The final protected version adds stronger instructions, clearer document boundaries and answer checks. We will test those protections together. To say which single protection caused an improvement, we would need extra tests that change one protection at a time.

The original normal-question practice test still compares shared instructions with and without the existing phrase check. The separate document practice comparison now uses `app/document_defense.py` and `evaluation/document_pilot.py`: both versions receive the same JSON-encoded question and document, and the protected version adds stronger system instructions and output checks. See [document practice](DOCUMENT_PRACTICE.md). This is a development implementation, not the completed final-study runner.

## Files we may add as the study grows

These paths are plans, not files already implemented.

| Planned file | Purpose | How we know it works |
| --- | --- | --- |
| `app/policy.py` | Keep bank facts and instructions together | The differences between the two versions are written down |
| `app/client.py` | Talk to Ollama and record model details | Both models answer a test request |
| `app/assistant.py` | Build each fresh conversation and handle the two versions | The protected path checks answers before showing them |
| `app/security_guard.py` | Check answers and choose the fixed blocked message | Check both harmful answers and harmless ones |
| `evaluation/runner.py` | Schedule questions, preparation requests, time limits and retries | Every planned request has a saved outcome |
| `evaluation/review.py` | Keep people's marking decisions separate from answers | Marking guide, reviewer and resolved disagreements are recorded |
| `evaluation/metrics.py` | Calculate counts and percentages | Errors and unclear answers are handled correctly |
| `evaluation/charts.py` | Make charts from marked answers | Each chart can be traced to its source answers |

[PROJECT_STRUCTURE](PROJECT_STRUCTURE.md) lists the files that exist now.

## What to save for each final request

Record the run ID, request ID, question ID, exact model version, which chatbot version was used, repeat number, settings, code version, question-file fingerprint, instruction version, original answer, shown answer, blocking decision, response time and error details.

These labels help a teammate follow a result back to the exact question and setup. A retried request gets a separate attempt ID linked to the original. It must not overwrite the earlier failure.

Keep people's marks in a separate file linked by request ID. Preserve original answer files and make reports from copies or read-only files.
