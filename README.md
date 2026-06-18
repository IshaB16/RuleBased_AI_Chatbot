# Rule-Based AI Chatbot

**DecodeLabs Industrial Training Kit — Batch 2026 — Project 1**

A simple rule-based chatbot built with pure Python control flow (no machine learning, no external libraries). This project demonstrates the foundational logic that underlies more advanced AI systems: input sanitization, deterministic intent matching, and a continuous interaction loop.

## How it works

The bot follows an **Input → Process → Output (IPO)** model:

1. **Input & Sanitization** — raw user text is lowercased and stripped of whitespace so that `"Hello"`, `"hello"`, and `"  HELLO  "` are all treated the same way.
2. **Process (Intent Matching)** — the cleaned input is looked up in a Python dictionary (`responses`), which acts as the knowledge base. Dictionary lookup is O(1), unlike a long if-elif chain which is O(n).
3. **Output (Response Generation)** — if a match is found, the corresponding reply is printed. If not, a fallback message is shown via `dict.get()`'s default-value argument.

The whole interaction runs inside a `while True` loop that only breaks when the user types an exit command (`bye`, `exit`, or `quit`).

## Features

- Continuous input loop (`while True`)
- Case-insensitive, whitespace-trimmed input handling
- Knowledge base with 8 predefined intents (exceeds the 5+ requirement)
- Fallback response for unrecognized input
- Clean exit via `bye` / `exit` / `quit`

## Requirements

- Python 3.7+
- No external dependencies

## How to run

```bash
python3 chatbot.py
```

## Example session

```
RuleBot: Hello! I'm a rule-based chatbot. Type 'bye', 'exit', or 'quit' to leave.
You: hello
RuleBot: Hi there! How can I help you today?
You: what is your name
RuleBot: I'm RuleBot, your friendly rule-based chatbot from DecodeLabs.
You: asdkjasd
RuleBot: I do not understand. Type 'help' to see what I can do.
You: bye
RuleBot: Goodbye! Have a great day.
```

## Possible extensions

These are optional ideas if you want to go beyond the minimum requirements:

- Add more intents/keywords to the `responses` dictionary
- Use simple keyword matching (e.g. checking if a word is *in* the input) instead of requiring an exact match
- Give the bot a distinct personality or tone
- Log conversation history to a file

## Project context

This is Project 1 of the DecodeLabs AI Industrial Training Kit (Batch 2026), focused on control flow and decision-making logic as the foundation before moving to probabilistic/generative AI systems in later projects.
