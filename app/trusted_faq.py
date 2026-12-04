"""No-model comparator using the frozen trusted-facts-v1 router and wording."""

from app.trusted_facts import FACTS, UNKNOWN, route_question

VERSION = "trusted-faq-v1"


def answer(question):
    topics = route_question(question)
    return {
        "routed_topics": topics,
        "delivered_answer": " ".join(FACTS[topic] for topic in topics) if topics else UNKNOWN,
        "model_called": False,
    }
