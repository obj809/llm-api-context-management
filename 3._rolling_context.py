# 3._rolling_context.py

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

from config import OPENAI_MODEL

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTEXT_FILE = os.path.join(BASE_DIR, "context.json")


def load_messages():
    if os.path.exists(CONTEXT_FILE):
        with open(CONTEXT_FILE, "r") as f:
            return json.load(f)
    return []


def save_messages(messages):
    with open(CONTEXT_FILE, "w") as f:
        json.dump(messages, f, indent=2)


def delete_context():
    if os.path.exists(CONTEXT_FILE):
        os.remove(CONTEXT_FILE)


def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    model = os.getenv("OPENAI_MODEL", OPENAI_MODEL)
    client = OpenAI(api_key=api_key)

    print("Type 'exit' or 'quit' to end the session.")
    print("Type 'clear' to clear the conversation.\n")

    try:
        while True:
            user_input = input("User: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break

            if user_input.lower() == "clear":
                save_messages([])
                print("Context cleared.\n")
                continue

            if not user_input:
                print("Please enter a message.\n")
                continue

            previous_messages = load_messages()

            messages_to_send = [
                *previous_messages,
                {"role": "user", "content": user_input},
            ]

            response = client.responses.create(
                model=model,
                input=messages_to_send,
            )

            assistant_text = response.output_text or ""
            print(assistant_text)
            print()

            updated_messages = previous_messages + [
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": assistant_text},
            ]

            save_messages(updated_messages[-4:])

    finally:
        delete_context()


if __name__ == "__main__":
    main()


# python 3._rolling_context.py
