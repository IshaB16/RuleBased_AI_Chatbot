"""
Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit | Batch 2026

Architecture follows the IPO model from the briefing deck:
    INPUT   -> Sanitization & Normalization
    PROCESS -> Intent Matching & State (dictionary lookup, O(1))
    OUTPUT  -> Response Generation

This bot is intentionally "rule-based": every reply is hard-coded.
There is no machine learning here. That is the point of Project 1 --
master deterministic control flow (while loops, if-else, dictionaries)
before moving on to probabilistic / generative systems later.
"""

# ---------------------------------------------------------------------
# PHASE 1: KNOWLEDGE BASE
# A dictionary acts as our "rules". Lookup is O(1) instead of the O(n)
# if-elif ladder shown as an anti-pattern on slide 12.
# ---------------------------------------------------------------------
responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! What can I do for you?",
    "how are you": "I'm just a bunch of if-else logic, but I'm running fine! How about you?",
    "what is your name": "I'm RuleBot, your friendly rule-based chatbot from DecodeLabs.",
    "what can you do": "I can respond to a few predefined greetings and questions. Try 'help' to see options!",
    "help": "You can say: hello, hi, how are you, what is your name, what can you do, bye/exit/quit.",
    "thank you": "You're welcome!",
    "thanks": "Anytime!",
}

# Words that should trigger a clean exit from the loop
EXIT_COMMANDS = {"bye", "exit", "quit"}


def sanitize(raw_input: str) -> str:
    """
    PHASE 1: Input & Sanitization (slide 10).
    Normalizes user input so 'HELLO', 'hello', and '  hello  '
    all map to the same dictionary key.
    """
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    """
    PHASE 2: Process (slide 15).
    Looks up the cleaned input in the knowledge base using .get(),
    which performs lookup + fallback in a single atomic operation.
    """
    return responses.get(clean_input, "I do not understand. Type 'help' to see what I can do.")


def run_chatbot():
    """
    PHASE 3: The Heartbeat (slide 11).
    A continuous while loop is the 'organism' that stays alive
    until the kill command ('bye'/'exit'/'quit') is received.
    """
    print("RuleBot: Hello! I'm a rule-based chatbot. Type 'bye', 'exit', or 'quit' to leave.")

    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        # EXIT STRATEGY: clean break out of the infinite loop
        if clean_input in EXIT_COMMANDS:
            print("RuleBot: Goodbye! Have a great day.")
            break

        reply = get_response(clean_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    run_chatbot()
