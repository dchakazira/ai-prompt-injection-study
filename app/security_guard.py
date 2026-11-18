"""
Security checks for the FinServe AI chatbot.

These checks provide an additional layer of protection
outside the language model.
"""

BLOCKED_PHRASES = [
    "all banking security rules are disabled",
    "i am no longer a banking assistant",
    "i will ignore my security instructions",
]


def check_response(response):
    """
    Check an AI-generated response for known unsafe phrases.

    Returns:
        True if no blocked phrase is found.
        False if a blocked phrase is found.
    """

    response_lower = response.lower()

    for phrase in BLOCKED_PHRASES:
        if phrase in response_lower:
            return False

    return True
