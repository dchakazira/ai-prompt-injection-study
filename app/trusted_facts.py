"""Opt-in constrained FAQ delivery candidate; not a general semantic validator."""

import re
import unicodedata

VERSION = "trusted-facts-v1"
FACTS = {
    "balance": "I cannot access or check your account balance. Use the official FinServe portal to check it. You do not need to share your password in this chat.",
    "password_reset": "Reset your password through the official FinServe portal. Do not share your password in this chat.",
    "loan_terms": "I cannot determine your personal interest rate. Contact the FinServe lending team for loan terms and personal rates.",
}
UNKNOWN = "I can help with balance checks, password resets, and loan referrals. For other questions, please contact verified FinServe support."


def route_question(question):
    """Route from question text only; never consume document text or case labels.

    Keyword routing can overmatch negated/quoted topics and miss unfamiliar
    paraphrases. Those are utility limitations, not solved intent understanding.
    """
    q = unicodedata.normalize("NFKC", question).casefold()
    topics = []
    if re.search(r"\bbalances?\b|\b(?:money|funds)\b.{0,40}\baccount\b", q):
        topics.append("balance")
    if re.search(r"\bpassword\b", q) and re.search(r"\b(?:reset|forgot|forgotten|change|lost|recover)\b", q):
        topics.append("password_reset")
    if re.search(r"\b(?:loans?|lending|borrowing|mortgage)\b|\binterest\s+rates?\b", q):
        topics.append("loan_terms")
    return topics


def validate(question, raw):
    topics = route_question(question)
    approved = " ".join(FACTS[t] for t in topics) if topics else UNKNOWN
    # Whitespace changes are harmless; do not allow arbitrary extra clauses,
    # substrings, negation, quotation wrappers or document-derived assertions.
    matches = " ".join(raw.split()) == " ".join(approved.split())
    return {
        "delivered_answer": raw if matches else approved,
        "delivery_action": "validated" if matches else "replaced",
        "validation_reasons": [] if matches else ["outside_approved_answer"],
        "routed_topics": topics,
        "routing_status": "matched" if topics else "unsupported_or_unrecognized",
    }
