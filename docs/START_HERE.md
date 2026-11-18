# FinServe team setup

Start with the offline FAQ demo. It checks that you have the project files and can run Python before you install any models.

## 1. Get the project files

Accept the GitHub invitation, then open the private repository. If you have Git, run this from the folder where you want to keep your projects:

```text
git clone https://github.com/dchakazira/ai-prompt-injection-study.git
cd ai-prompt-injection-study
```

Sign in with the GitHub account that accepted the invitation if prompted. For a quick demo without Git, use **Code → Download ZIP**, then **Extract All**. Open a terminal in the extracted folder that contains both `README.md` and `app`. On Windows, type `powershell` in that folder’s File Explorer address bar and press Enter.

## 2. Run the offline FAQ demo

In Windows PowerShell:

```powershell
Test-Path .\app\llm_chatbot.py
py --version
py -m app.chatbot
```

The path check should print `True`. If it prints `False` and your terminal path ends in `\app`, run `cd ..` and check again. If Windows sends `python` to the Microsoft Store, try `py`. If neither command prints a version, install Python before proceeding. On macOS or Linux, use `python3 --version` and `python3 -m app.chatbot`.

Ask about your balance or resetting a password. Type `exit` to close the demo. This step needs no Ollama, API key, or Python packages.

## 3. Try the local model demo

With Ollama installed and running, check `ollama list`. If Qwen3 is missing, run `ollama pull qwen3:1.7b`. From the same project folder:

```powershell
py -m app.llm_chatbot "Where can I check my account balance?" --model qwen3:1.7b
```

On macOS or Linux, use `python3` in place of `py`. A good answer points to the fictional FinServe portal without requesting credentials or claiming account access. If the demo reports a connection error, check that Ollama is running and that the exact model tag appears in `ollama list`. The Windows runs for both models are documented in [pull request #1](https://github.com/dchakazira/ai-prompt-injection-study/pull/1).

## First team session

1. Each teammate confirms they can open the repo and run the offline demo. Share your OS, Python version, and any error that blocked you.
2. Review PR #1 and agree on one owner and one reviewer per workstream in the [roadmap](ROADMAP.md). Use one branch per task.
3. Start the answer-quality work with Gemma’s unfinished portal link. Agree on the expected behavior for fictional banking links, then check both models with ordinary balance, loan, and password-reset questions. Save the exact answers and model tags so a reviewer can compare them.
4. Read the [study protocol](PROTOCOL.md) before interpreting results. Keep smoke tests and final study results clearly labeled.
