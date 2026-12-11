"""
CodeAlpha Python Programming Internship
Project 1: Basic Chatbot

A simple rule-based chatbot that responds to predefined messages.
No external packages or internet connection are required.
"""

import random

# Each key is a recognized phrase; each value is a list of possible replies.
RESPONSES = {
    "hello": ["Hi!", "Hello there!", "Hey! How can I help you?"],
    "hi": ["Hello!", "Hi! How are you doing?"],
    "how are you": ["I'm fine, thanks!", "Doing well. Thanks for asking!"],
    "what is your name": ["I'm CodeAlpha Bot, a simple Python chatbot."],
    "help": ["You can say hello, ask how I am, ask my name, or say bye."],
    "thank you": ["You're welcome!", "Happy to help!"],
    "bye": ["Goodbye!", "See you later!", "Have a great day!"],
    "exit": ["Goodbye!", "See you next time!"],
}


def get_response(message):
    """Find a predefined response for the user's message."""
    cleaned_message = message.strip().lower()

    if not cleaned_message:
        return "Please type something so I can respond.", False

    # Match complete phrases first.
    if cleaned_message in RESPONSES:
        reply = random.choice(RESPONSES[cleaned_message])
        should_exit = cleaned_message in {"bye", "exit"}
        return reply, should_exit

    # Also recognize simple greetings within a longer sentence.
    words = cleaned_message.split()
    if "hello" in words or "hi" in words:
        return random.choice(RESPONSES["hello"]), False

    return (
        "I'm not sure how to respond to that yet. Type 'help' to see what I understand.",
        False,
    )


def main():
    """Run the chatbot conversation until the user exits."""
    print("=" * 52)
    print("                 CODEALPHA CHATBOT")
    print("=" * 52)
    print("Bot: Hi! I'm CodeAlpha Bot. Type 'help' for suggestions.")
    print("Bot: Type 'bye' or 'exit' whenever you want to stop.\n")

    while True:
        user_message = input("You: ")
        response, should_exit = get_response(user_message)
        print("Bot:", response)

        if should_exit:
            break

    print("\nChat session ended.")


if __name__ == "__main__":
    main()
