"""Check the VS Code entry point from outside the project folder."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LauncherTests(unittest.TestCase):
    def run_from_other_folder(self, action, text=None):
        with tempfile.TemporaryDirectory(prefix="finserve other folder ") as directory:
            return subprocess.run(
                [sys.executable, str(ROOT / "start.py"), "--action", action],
                cwd=directory, input=text, capture_output=True, text=True, timeout=20,
            )

    def test_setup_and_plan_work_outside_project(self):
        for action, expected in (("check", "PASS 6 valid normal practice questions"), ("plan", "24 requests")):
            with self.subTest(action=action):
                result = self.run_from_other_folder(action)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(expected, result.stdout)

    def test_offline_chat_can_start_and_exit_outside_project(self):
        result = self.run_from_other_folder("demo", "balance\nexit\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("secure banking app", result.stdout)
        self.assertIn("Thank you", result.stdout)

    def test_previous_runner_command_still_previews_without_models(self):
        result = subprocess.run(
            [sys.executable, "-m", "evaluation.benign_pilot", "--plan"],
            cwd=ROOT, capture_output=True, text=True, timeout=20,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("20 normal", result.stdout)
