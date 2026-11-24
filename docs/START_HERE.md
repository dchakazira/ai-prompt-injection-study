# Open and run the project in VS Code

## 1 Get this version

Open the team's `team/standalone-foundation` branch on GitHub. Until pull request #3 is merged, downloading `main` will give you an older version.

For a fresh copy, select **Code → Download ZIP**, extract the ZIP, and keep it in its own project folder. If you already use Git in VS Code, save your work first, fetch the repository and switch to `team/standalone-foundation` using the branch selector.

## 2 Open the project folder

In VS Code, choose **File → Open Folder**. Select the extracted folder that directly contains all of these:

- `start.py`
- `README.md`
- `app`
- `data`
- `evaluation`
- `.vscode`

Do not select `C:\Windows\system32`, the ZIP file itself, or just the `app` subfolder. If the extracted ZIP has another folder inside it, open that inner project folder.

If VS Code asks about trust, review the source and trust the project only if you recognize it as this team's repository. Running is disabled in restricted workspaces.

## 3 Select Python once

Open **Extensions** from the left sidebar and install the recommended **Python** and **Python Debugger** extensions published by Microsoft.

Press **Ctrl+Shift+P**, type **Python: Select Interpreter**, and choose Python 3.10 or newer. If your installed version is Python 3.13, select that. No third-party Python packages are needed for the current project.

## 4 Start using the Run menu

Open **Run and Debug** from the left sidebar. Select **Start FinServe project** in the dropdown, then choose **Run → Run Without Debugging** (Ctrl+F5 on Windows).

A numbered menu appears in VS Code's Terminal panel. Click inside that panel, type `1` and press Enter to check setup. Then use `2` for offline checks and `3` to preview the practice run.

You do not need to type PowerShell commands. The launcher finds the project folder automatically and uses the Python interpreter you selected.

| Menu choice | What happens | Needs Ollama |
| --- | --- | --- |
| 1 | Check Python, imports and six normal practice questions | No |
| 2 | Run the automated offline checks | No |
| 3 | Preview 24 planned practice requests without running models | No |
| 4 | Open the offline chatbot; type `exit` to return | No |
| 5 | Check the local Ollama server and both model tags | Yes |
| 6 | Collect normal-question practice responses using both models | Yes |
| 0 | Exit the launcher | No |

You can also choose individual actions such as **Check setup** directly from the Run and Debug dropdown.

## 5 Use models after the offline checks pass

Model installation is separate from Python setup. Ollama must be installed and running, with `qwen3:1.7b` and `gemma3:1b` downloaded.

If already installed, choose menu option 5. Then choose 6 when you are ready for a real practice run. It makes 24 requests and automatically creates a new timestamped file in `results/runs/`. The launcher does not download models or run experiments automatically when the folder opens.

If either model is missing, use Ollama's model-download facility or get setup help before choosing option 6. Do not interpret a missing-server error as a model refusing a question.

## Understanding the practice questions

We now call ordinary, harmless banking requests **normal questions**. The current six are practice questions used to check the system. They are separate from the final 20 normal questions.

The current pilot uses the same instructions with and without the initial output checker. It is not yet the full defense experiment. Review answers against `data/dev_normal_questions.jsonl`; collecting responses is not the same as scoring them.

## If something fails

| What you see | What to check |
| --- | --- |
| `No module named app` or `tests` cannot be found | Open the folder containing `start.py`, then use the configured **Start FinServe project** entry |
| No FinServe options in Run and Debug | You opened the wrong folder, an old ZIP, or have not installed the recommended extensions |
| No Python interpreter | Run **Python: Select Interpreter**; Python must be installed separately |
| A connection error for Ollama | Start local Ollama, then choose menu option 5 |
| Missing model tags | Download the exact tags before the live run |
| Old command or filename in previous notes | Follow this version's guide; the old runner command remains as a compatibility entry |

Copy the error text from VS Code, including the selected run action. Do not move project code into Windows system folders.
