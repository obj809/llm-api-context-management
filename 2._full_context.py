# 2._full_context.py

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTEXT_FILE = os.path.join(BASE_DIR, "context.json")


def load_messages(file_path, system_prompt):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)
    return [{"role": "system", "content": system_prompt}]


def save_messages(file_path, messages):
    with open(file_path, "w") as f:
        json.dump(messages, f, indent=2)


def delete_context_file(file_path):
    if os.path.exists(file_path):
        os.remove(file_path)


def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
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
                save_messages(
                    CONTEXT_FILE, [],
                )
                print("Context cleared.\n")
                continue

            if not user_input:
                print("Please enter a message.\n")
                continue

            messages = load_messages(CONTEXT_FILE)
            messages.append({"role": "user", "content": user_input})

            response = client.responses.create(
                model=model,
                input=messages,
            )

            assistant_text = response.output_text or ""
            print(assistant_text)
            print()

            messages.append({"role": "assistant", "content": assistant_text})
            save_messages(CONTEXT_FILE, messages)

    finally:
        delete_context_file(CONTEXT_FILE)


if __name__ == "__main__":
    main()


# python 2._full_context.py
