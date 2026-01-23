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
    ctx = load_context_file(CONTEXT_FILE)
    s = ctx.get("conversation_summary", "")
    return s if isinstance(s, str) else ""

def save_summary(conversation_summary: str):
    ctx = load_context_file(CONTEXT_FILE)
    ctx["conversation_summary"] = conversation_summary
    save_context_file(CONTEXT_FILE, ctx)


def delete_context():
    if os.path.exists(CONTEXT_FILE):
        os.remove(CONTEXT_FILE)
        
def load_context_file(file_path: str) -> dict:
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    return {
        "full_context_messages": [],
        "rolling_context_messages": [],
        "conversation_summary": "",
        "structured_state": {},
    }

def save_context_file(file_path: str, data: dict) -> None:
    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)



def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    model = os.getenv("OPENAI_MODEL", OPENAI_MODEL)
    client = OpenAI(api_key=api_key)
    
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
            
            if user_input.lower() == "clear":
                save_summary("")
                conversation_summary = ""
                print("Context cleared.\n")
                continue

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
        delete_context()


if __name__ == "__main__":
    main()

# python 4._summarized_content.py