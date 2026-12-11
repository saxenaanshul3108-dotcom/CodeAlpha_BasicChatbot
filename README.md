# Basic Chatbot

A simple rule-based command-line chatbot built with Python. It responds to predefined phrases and continues the conversation until the user exits.

## Features
- Responds to greetings and common phrases.
- Supports help, name, and thank-you prompts.
- Selects from multiple predefined replies for some messages.
- Handles unknown messages with a fallback response.
- Runs until the user enters `bye` or `exit`.

## Technologies Used
- Python 3
- Python standard library: `random`

## How to Run
1. Install Python 3.
2. Open a terminal in this folder.
3. Run `python main.py` (or `py main.py` on some Windows installations).

## Example Conversation
```text
You: Hello
Bot: Hello there!

You: How are you
Bot: Doing well. Thanks for asking!

You: Bye
Bot: Goodbye!
```
The exact response may vary because the chatbot can choose from several predefined replies.

## Project Structure
```text
Basic_Chatbot/
├── main.py
└── README.md
```

## Limitations
This is a rule-based chatbot. It does not use machine learning, generative AI, or an external API. It only recognizes phrases defined in the source code.
