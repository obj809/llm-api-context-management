# 5._structured_state.py

# 5._structured_state.py

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

from conversation import GENERIC_TRIP_CONVERSATION
from config import OPENAI_MODEL

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTEXT_FILE = os.path.join(BASE_DIR, "context.json")


def load_state():
    ctx = load_context_file(CONTEXT_FILE)
    s = ctx.get("structured_state", {})
    return s if isinstance(s, dict) else {}


def save_state(state: dict):
    ctx = load_context_file(CONTEXT_FILE)
    ctx["structured_state"] = state
    save_context_file(CONTEXT_FILE, ctx)


def delete_context():
    if os.path.exists(CONTEXT_FILE):
        os.remove(CONTEXT_FILE)


def build_state_from_conversation(client: OpenAI, model: str) -> dict:
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": (
                    "Extract a structured JSON state from the conversation. "
                    "Return JSON only (no markdown, no extra text). "
                    "Include only confirmed facts.\n\n"
                    "Schema:\n"
                    "{\n"
                    '  "destination_country": string,\n'
                    '  "timeframe": string,\n'
                    '  "duration_days": number,\n'
                    '  "first_time_visit": boolean,\n'
                    '  "cities": [string],\n'
                    '  "max_flight_hours": number,\n'
                    '  "pace": string,\n'
                    '  "activities": [string],\n'
                    '  "transport": [string]\n'
                    "}"
                ),
            },
            *GENERIC_TRIP_CONVERSATION,
        ],
    )

    raw = response.output_text or ""

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Model did not return valid JSON.\nRaw output:\n{raw}") from e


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

    state = load_state()

    if not state:
        state = build_state_from_conversation(client, model)
        save_state(state)

    print("\n--- Stored state (context.json) ---\n")
    print(json.dumps(state, indent=2))
    print("\nType 'exit' or 'quit' to end the session.\n")

    try:
        while True:
            user_input = input("User: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break

            if user_input.lower() == "clear":
                save_state({})
                state = {}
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
                        "content": (
                            "Answer briefly. Use the provided JSON state as context. "
                            "Do not modify or extend the state unless the user explicitly asks you to."
                        ),
                    },
                    {
                        "role": "user",
                        "content": (
                            f"STATE (JSON):\n{json.dumps(state)}\n\n"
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


# python 5._structured_state.py
