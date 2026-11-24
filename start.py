"""Start the FinServe team project from VS Code without typing shell commands."""

import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ACTIONS = {
    "check": ("Check project setup", ["-m", "app.doctor"]),
    "tests": ("Run offline checks", ["-m", "unittest", "discover", "-s", "tests", "-v"]),
    "plan": ("Preview normal-question practice run", ["-m", "evaluation.normal_question_pilot", "--plan"]),
    "demo": ("Open offline chatbot", ["-m", "app.chatbot"]),
    "models": ("Check local Ollama and model installation", ["-m", "app.doctor", "--ollama"]),
    "pilot": ("Run normal-question practice with both local models", None),
}


def run_action(action):
    label, arguments = ACTIONS[action]
    if action == "pilot":
        name = datetime.now(timezone.utc).strftime("normal-questions-%Y%m%dT%H%M%S-%fZ.jsonl")
        arguments = ["-m", "evaluation.normal_question_pilot", "--output", str(ROOT / "results" / "runs" / name)]
    print("\n" + label, flush=True)
    # Use the interpreter selected in VS Code and an explicit root, never a shell.
    completed = subprocess.run([sys.executable, *arguments], cwd=ROOT, shell=False)
    if completed.returncode:
        print("This step did not finish successfully. Copy the error shown above so we can fix it.", flush=True)
    return completed.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--action", choices=tuple(ACTIONS))
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Please select Python 3.10 or newer in VS Code.\n")
    if args.action:
        return run_action(args.action)
    while True:
        print("\nFinServe team project")
        print("Start with 1, then 2 and 3. These steps do not need Ollama.")
        choices = list(ACTIONS)
        for number, key in enumerate(choices, 1):
            print(f"{number}. {ACTIONS[key][0]}")
        print("0. Exit")
        try:
            choice = input("Choose a number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nFinished.")
            return 0
        if choice == "0":
            return 0
        if not choice.isdigit() or not 1 <= int(choice) <= len(choices):
            print("Choose one of the numbers above.")
            continue
        try:
            run_action(choices[int(choice) - 1])
        except KeyboardInterrupt:
            print("\nStopped the current step.")


if __name__ == "__main__":
    raise SystemExit(main())
