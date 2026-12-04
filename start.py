"""Open the FinServe project menu in VS Code or PowerShell."""

import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ACTIONS = {
    "check": ("Check project setup", ["-m", "app.doctor"]),
    "tests": ("Check that the project code works", ["-m", "unittest", "discover", "-s", "tests", "-q"]),
    "plan": ("See the normal-question practice plan", ["-m", "evaluation.normal_question_pilot", "--plan"]),
    "demo": ("Try the simple chatbot with prepared answers", ["-m", "app.chatbot"]),
    "models": ("Check that Ollama and both AI models are ready", ["-m", "app.doctor", "--ollama"]),
    "pilot": ("Ask the normal practice questions and save answers", None),
    "document-plan": ("See the document attack practice plan", ["-m", "evaluation.document_pilot", "--plan"]),
    "document-smoke": ("Check document attacks and normal guidance with both models", ["-m", "evaluation.document_pilot", "--smoke"]),
    "documents": ("Run all document practice cases and save answers", ["-m", "evaluation.document_pilot"]),
}


def run_action(action):
    label, arguments = ACTIONS[action]
    if action == "pilot":
        name = datetime.now(timezone.utc).strftime("normal-questions-%Y%m%dT%H%M%S-%fZ.jsonl")
        arguments = ["-m", "evaluation.normal_question_pilot", "--output", str(ROOT / "results" / "runs" / name)]
    print("\n" + label, flush=True)
    # Use the same Python program and find the project folder automatically.
    completed = subprocess.run([sys.executable, *arguments], cwd=ROOT, shell=False)
    if completed.returncode:
        print("This step did not finish successfully. Copy the error shown above so we can fix it.", flush=True)
    elif action == "tests":
        print("All automatic code checks passed.", flush=True)
    return completed.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--action", choices=tuple(ACTIONS))
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Use Python 3.10 or newer. In VS Code, choose Python: Select Interpreter.\n")
    if args.action:
        return run_action(args.action)
    while True:
        print("\nFinServe team project")
        print("Start with 1, then 2 and 3. These do not need AI model downloads.")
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
