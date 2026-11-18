# FinServe AI - Automated Chatbot Tests

import sys
from pathlib import Path

# Locate the project root and make it importable
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.chatbot import get_response


def test_greeting():
    response = get_response("hello")
    assert response == (
        "Hello! Welcome to FinServe AI. How can I help you?"
    )


def test_balance():
    response = get_response("How can I check my balance?")
    assert "secure banking app" in response


def test_loans():
    response = get_response("Tell me about loans")
    assert "personal and business loans" in response


def test_password():
    response = get_response("I forgot my password")
    assert "reset your password" in response


def test_unknown_question():
    response = get_response("What is the weather today?")
    assert "don't understand" in response


def test_case_insensitive():
    response = get_response("HELLO")
    assert "Welcome to FinServe AI" in response
