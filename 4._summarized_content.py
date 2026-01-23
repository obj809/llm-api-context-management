# 4._summarized_content.py

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

from conversation import GENERIC_TRIP_CONVERSATION
from config import OPENAI_MODEL

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTEXT_FILE = os.path.join(BASE_DIR, "context.json")


def load_summary():
    if os.path.exists(CONTEXT_FILE):
        with open(CONTEXT_FILE, "r") as f:
            data = json.load(f)
            return data.get("conversation_summary", "")
    return ""


def save_summary(conversation_summary: str):
    with open(CONTEXT_FILE, "w") as f:
        json.dump({"conversation_summary": conversation_summary}, f, indent=2)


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

    # 1) Load or generate the summary once
    conversation_summary = load_summary()

    if not conversation_summary:
        summary_response = client.responses.create(
            model=model,
            input=[
                {
                    "role": "system",
                    "content": (
                        "Summarize the conversation in exactly one paragraph. "
                        "Include only confirmed details and constraints. "
                        "No bullet points, no headings, no extra commentary."
                    ),
                },
                *GENERIC_TRIP_CONVERSATION,
            ],
        )

        conversation_summary = summary_response.output_text or ""
        save_summary(conversation_summary)

    print("\n--- Stored summary (raw) ---\n")
    print(conversation_summary)
    print("\nType 'exit' or 'quit' to end the session.\n")

    try:
        while True:
            user_input = input("User: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break

            if not user_input:
                print("Please enter a message.\n")
                continue

            response = client.responses.create(
                model=model,
                input=[
                    {
                        "role": "system",
                        "content": "Answer briefly unless the user explicitly asks for detailed planning.",
                    },
                    {
                        "role": "user",
                        "content": (
                            f"{conversation_summary}\n\n"
                            f"User request: {user_input}"
                        ),
                    },
                ],
            )

            print()
            print(f"Assistant: {response.output_text or ''}")
            print()

    finally:
        # Always delete context.json when exiting the CLI
        delete_context()


if __name__ == "__main__":
    main()

# python 4._summarized_content.py