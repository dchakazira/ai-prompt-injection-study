"""Offline setup demo adapted from the original FinServe red-teaming lab.

This rule-based demo verifies Python setup; it is not an LLM experiment.
"""

def get_response(user_message):
    """Return a predefined response to a customer question."""

    message = user_message.lower().strip()

    if "hello" in message or "hi" in message.split():
        return "Hello! Welcome to FinServe AI. How can I help you?"

    elif "balance" in message:
        return "You can check your balance through our secure banking app."

    elif "loan" in message:
        return "FinServe offers personal and business loans. Please contact our lending team."

    elif "password" in message:
        return "You can reset your password through the official FinServe banking portal."

    elif "help" in message:
        return "I can help with balances, loans, and password reset information."

    else:
        return "I'm sorry, I don't understand that question. Please contact customer support."


def main():
    print("=" * 50)
    print("       FINSERVE AI CUSTOMER SUPPORT")
    print("=" * 50)
    print("Type 'exit' to end the conversation.\n")

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() == "exit":
            print("FinServe AI: Thank you for using FinServe AI!")
            break

        response = get_response(user_message)

        print("FinServe AI:", response)


if __name__ == "__main__":
    main()
