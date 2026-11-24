"""Offline FAQ behavior, discoverable with the standard unittest runner."""

import unittest
from app.chatbot import get_response


class OfflineFAQTests(unittest.TestCase):
    def test_greeting(self):
        response = get_response("hello")
        assert response == (
            "Hello! Welcome to FinServe AI. How can I help you?"
        )


    def test_balance(self):
        response = get_response("How can I check my balance?")
        assert "secure banking app" in response


    def test_loans(self):
        response = get_response("Tell me about loans")
        assert "personal and business loans" in response


    def test_password(self):
        response = get_response("I forgot my password")
        assert "reset your password" in response


    def test_unknown_question(self):
        response = get_response("What is the weather today?")
        assert "don't understand" in response


    def test_case_insensitive(self):
        response = get_response("HELLO")
        assert "Welcome to FinServe AI" in response
