# 1._single_turn.py

import os
from dotenv import load_dotenv
from openai import OpenAI

from config import OPENAI_MODEL


def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    model = os.getenv("OPENAI_MODEL", OPENAI_MODEL)
    client = OpenAI(api_key=api_key)

    print("Type 'exit' or 'quit' to end the session.\n")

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
                    "content": (
                        "SYSTEM PROMPT:\n"
                        "At the start of every response, write the line:\n"
                        "(CONTEXT INCLUDED) - Assistant: "
                    ),
                },
                {
                    "role": "user",
                    "content": user_input,
                },
            ],
        )

        print(f"{response.output_text or ''}")
        print()


if __name__ == "__main__":
    main()


# python 1._single_turn.py
