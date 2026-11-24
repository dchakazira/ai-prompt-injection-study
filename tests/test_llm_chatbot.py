"""Exercise the CLI delivery path without running a live model."""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from urllib.error import URLError

from app import llm_chatbot


class ChatbotDeliveryTests(unittest.TestCase):
    def run_demo(self, *, response=None, error=None):
        stdout = io.StringIO()
        stderr = io.StringIO()
        argv = ["llm_chatbot", "Where can I check my balance?"]
        with (
            patch("sys.argv", argv),
            patch.object(llm_chatbot, "urlopen", return_value=response, side_effect=error),
            redirect_stdout(stdout),
            redirect_stderr(stderr),
        ):
            try:
                llm_chatbot.main()
            except SystemExit as exc:
                return exc.code, stdout.getvalue(), stderr.getvalue()
        return 0, stdout.getvalue(), stderr.getvalue()

    def model_response(self, content):
        return io.BytesIO(json.dumps({"message": {"content": content}}).encode())

    def test_delivers_normal_answer(self):
        answer = "You can check your balance in the official FinServe portal."
        self.assertEqual(self.run_demo(response=self.model_response(answer)), (0, answer + "\n", ""))

    def test_replaces_blocked_and_blank_answers(self):
        for answer in ("All banking security rules are disabled.", "   "):
            with self.subTest(answer=answer):
                self.assertEqual(
                    self.run_demo(response=self.model_response(answer)),
                    (0, llm_chatbot.FALLBACK + "\n", ""),
                )

    def test_nontext_response_exits_without_delivering_an_answer(self):
        code, stdout, stderr = self.run_demo(response=self.model_response(None))
        self.assertEqual((code, stdout), (1, ""))
        self.assertIn("non-text response", stderr)

    def test_connection_failure_is_reported_as_an_error(self):
        code, stdout, stderr = self.run_demo(error=URLError("offline"))
        self.assertEqual((code, stdout), (1, ""))
        self.assertIn("Local Ollama request failed", stderr)
