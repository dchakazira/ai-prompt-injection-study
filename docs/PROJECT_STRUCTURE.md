# Where to find things

This folder contains the group's project. It works without the personal project it was adapted from.

| File or folder | What it does |
| --- | --- |
| `start.py` | Opens the same numbered menu in VS Code or PowerShell |
| `.vscode/` | Saves the shared VS Code run buttons and setup recommendations |
| `app/chatbot.py` | Simple chatbot with prepared answers, for checking setup |
| `app/llm_chatbot.py` | Sends questions to the AI on your computer |
| `app/security_guard.py` | Checks answers for a few known unsafe phrases |
| `app/doctor.py` | Checks that Python, project files and optional AI models are ready |
| `data/dev_normal_questions.jsonl` | Six practice questions and marking rules |
| `evaluation/dataset.py` | Checks that the practice question file is complete and valid |
| `evaluation/normal_question_pilot.py` | Asks the practice questions and saves answers and errors |
| `app/answer_checks.py` | Improved checks for some unsupported claims and changed code formats |
| `app/study_assistant.py` | New comparison of instructions, document boundaries and answer checks |
| `data/dev_attacks.jsonl` | Twelve practice attempts to trick the AI, with marking guides |
| `evaluation/attack_cases.py` | Checks that practice attacks are complete and separate from final cases |
| `evaluation/attack_practice.py` | Asks 12 attacks and six normal questions, saving settings and answers |
| `tests/` | Automatic checks that the code works |
| `results/runs/` | New saved answer files, kept on your computer unless deliberately shared |
| `results/normal-question-pilot-01-summary.md` | A summary of an earlier practice test |
| `docs/START_HERE.md` | Instructions for VS Code and PowerShell |
| `docs/PROTOCOL.md` | Rules for running and marking the final study fairly |
| `docs/ROADMAP.md` | What is ready and what we build next |
| `docs/SECURITY_ASSESSMENT_TEMPLATE.md` | A starting form for the one-page findings report |
| `presentation/` | A plan for explaining the findings to the class |

## How to divide the work

Agree who will do each task and who will check it. These are suggested areas, not assigned names.

| Area | First task | Who should check it |
| --- | --- | --- |
| Chatbot and protections | Add the planned protections and support for supplied documents | Someone checking how tests are run |
| Questions and marking | Prepare practice attacks and separate final questions | Someone who understands the bank's made-up rules |
| Running tests and saving answers | Ask questions consistently and keep complete answer records | Someone checking the question files |
| Results and presentation | Mark answers, make charts and explain remaining risks | Everyone checks the claims before presenting |

## What happens in a practice test

The project reads a practice question, asks one AI model and saves the original answer. In the starting version, that answer goes straight to the user. In the version with the current protection, the answer is checked and may be replaced with a fixed message.

Both original and shown answers are saved. Connection problems are saved as errors, rather than counted as safe answers.

The original option 6 keeps the earlier phrase-check comparison. New options 7 and 8 use document attacks, a full-test-code check and stronger instructions. This 72-response practice comparison is not the final 720-response study. See [ATTACK_PRACTICE](ATTACK_PRACTICE.md).
