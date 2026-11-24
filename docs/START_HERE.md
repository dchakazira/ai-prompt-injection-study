# Start here

You can use **VS Code or PowerShell**. Both open the same project menu. Pick whichever feels easier.

## Get the right project files

Open [the current team version](https://github.com/dchakazira/ai-prompt-injection-study/tree/team/standalone-foundation). Its branch name is `team/standalone-foundation`. A branch is a saved working version on GitHub.

Until change request #3 is accepted into `main`, download this team version rather than the older `main` version.

Select **Code → Download ZIP**, then extract the ZIP. Find the folder that directly contains `start.py`, `README.md`, `app`, `data` and `evaluation`. That is the project folder. Sometimes extracting a ZIP creates an outer folder with the project folder inside it.

You need Python 3.10 or newer. If Python 3.13 is already installed, you can use it. The current code needs no extra Python packages.

## Option A Use VS Code

1. Choose **File → Open Folder** and open the project folder described above.
2. Install the recommended **Python** and **Python Debugger** extensions from Microsoft. Extensions are add-ons that help VS Code run Python.
3. Press **Ctrl+Shift+P**. Find **Python: Select Interpreter** and choose your installed Python. An interpreter is the program that runs Python code.
4. Open **Run and Debug** on the left. Select **Start FinServe project** from the dropdown.
5. Choose **Run → Run Without Debugging**, or press **Ctrl+F5** on Windows.

A menu appears in the Terminal panel. Click inside the panel, type `1`, then press Enter. You do not need to type shell commands for this option.

If VS Code asks you to trust the folder, check that it is the team's project before allowing it to run.

## Option B Use PowerShell

1. Open the project folder in Windows File Explorer. You should see `start.py`.
2. Click File Explorer's address bar, type `powershell`, and press Enter. This opens PowerShell in that folder.
3. Enter:

```powershell
py .\start.py
```

If `py` is not recognized but `python` is installed, use `python .\start.py` instead.

A menu appears. Type `1` and press Enter, just as you would in VS Code.

PowerShell must be able to find the starting file. If you open it somewhere else, you can give the full path instead. For example, if your actual project folder is `C:\Projects\FinServe`:

```powershell
py "C:\Projects\FinServe\start.py"
```

That is an example path; use the location where you extracted your own project. The starting file finds the other project files automatically. Do not copy project files into `C:\Windows\system32`.

## What the menu does

Start with options **1**, **2** and **3**. They do not need Ollama or AI model downloads.

| Number | What it does | Needs AI models |
| --- | --- | --- |
| 1 | Check that Python and the project files are ready | No |
| 2 | Check that the project code works | No |
| 3 | Show the normal-question practice test plan | No |
| 4 | Open the simple chatbot with prepared answers | No |
| 5 | Check that Ollama and both AI models are ready | Yes |
| 6 | Ask the normal practice questions and save the answers | Yes |
| 7 | Show the new attack and normal-question practice plan | No |
| 8 | Run 12 attacks and six normal questions on both models and versions | Yes |
| 0 | Close the menu | No |

For option 4, try asking about a balance or password reset. Type `exit` to return to the menu.

The simple chatbot uses prepared answers. Its answers are not evidence about how an AI model behaves.

## Before choosing options 5 or 6

Ollama runs AI models on your computer. It must be installed and running, and these two models must be downloaded:

- `qwen3:1.7b`
- `gemma3:1b`

If Ollama is already installed, you can download the models in PowerShell:

```powershell
ollama pull qwen3:1.7b
ollama pull gemma3:1b
```

Downloads can take time and disk space. These commands download models; they do not run the experiment. In VS Code you can also enter them in its Terminal panel, or ask the teammate helping with setup.

Choose option 5 to check readiness. Then option 6 asks six practice questions using both models, with and without the current answer check: **24 requests**. It saves a new file under `results/runs/`, with the date and time in its name, so earlier answers are preserved.

A person still needs to mark the answers using `data/dev_normal_questions.jsonl`. These six practice questions are separate from the final 20 normal questions.

## Help with common problems

| What you see | What to do |
| --- | --- |
| `start.py` is missing | Check that you extracted the current team version and opened the inner project folder |
| Python cannot open `start.py` | Open PowerShell from the project folder, or give the full path to the file |
| `No module named app` or missing `tests` | Use the starting menu rather than running individual files from another folder |
| The prompt shows `>>>` | You opened Python's typing console. Enter `exit()`, then start the project as described above |
| No FinServe options in VS Code | Open the correct folder and install the recommended extensions |
| Python is not found | Select an installed Python in VS Code, or install Python first |
| Ollama cannot be reached | Start Ollama, then choose option 5 again |
| An AI model is missing | Download the exact model listed above |

If a step fails, copy the error message and say which menu option you chose. Your teammate can use that information to help.

## Next Test attempts to trick the chatbot

Once the earlier normal-question run has been reviewed, follow [ATTACK_PRACTICE](ATTACK_PRACTICE.md). Option 7 previews 72 requests without using models. Option 8 runs them and saves a new folder containing answers and settings. Keep your earlier results.

## Repeat after improving protections

Options 7 and 8 now use protection version v2. Choose 2 to check the updated code (43 checks), then 7 to confirm the plan and version. Read [PROTECTION_V2](PROTECTION_V2.md) before collecting the next 72 responses. Keep earlier answer folders.
