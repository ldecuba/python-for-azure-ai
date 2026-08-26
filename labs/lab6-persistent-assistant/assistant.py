"""
Lab 6: Assistant with Persistent Logging
See README.md in this folder for the full brief.
This extends the final project from the course (Module 20).

Setup:
    pip install azure-ai-projects azure-identity openai python-dotenv

Run:
    python assistant.py
"""

import os
import json
from datetime import datetime, timedelta

from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

load_dotenv()

LOG_FILE = "log.jsonl"


def get_client():
    project = AIProjectClient(
        endpoint=os.getenv("PROJECT_ENDPOINT"),
        credential=DefaultAzureCredential(),
    )
    return project.get_openai_client()


def log_exchange(question: str, answer: str) -> None:
    """Append one JSON object per line to LOG_FILE (JSON Lines format)."""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "answer": answer,
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


def summarize_last_session() -> str:
    """
    TODO:
    - If LOG_FILE doesn't exist, return "No previous sessions found."
    - Otherwise read all lines, count how many exchanges happened in the
      most recent session (e.g. entries within the same hour as the last one),
      and return a one-line summary like:
      "Last used: 3 exchanges, 2 hours ago"
    """
    raise NotImplementedError


def export_conversation(conversation: list[dict], filename: str) -> None:
    """Write the conversation to a Markdown file with **You:** / **Assistant:** labels."""
    with open(filename, "w") as f:
        for msg in conversation:
            label = "**You:**" if msg["role"] == "user" else "**Assistant:**"
            f.write(f"{label} {msg['content']}\n\n")


if __name__ == "__main__":
    client = get_client()
    model = os.getenv("MODEL_DEPLOYMENT", "gpt-4o-mini")

    print(summarize_last_session())
    print("Azure AI Assistant. Type 'exit' to quit, '/reset' to clear history, "
          "'/save <file>.md' to export.\n")

    conversation = []

    while True:
        user_input = input("You: ")

        if user_input.strip().lower() == "exit":
            break

        if user_input.strip() == "/reset":
            conversation = []
            print("Conversation cleared.\n")
            continue

        if user_input.startswith("/save "):
            filename = user_input.split(" ", 1)[1]
            export_conversation(conversation, filename)
            print(f"Saved to {filename}\n")
            continue

        conversation.append({"role": "user", "content": user_input})

        # TODO: wrap this call in the retry logic from Module 19 / Lab 3
        # so a dropped connection mid-stream doesn't kill the session.
        print("Assistant: ", end="", flush=True)
        stream = client.responses.create(model=model, input=conversation, stream=True)

        full_reply = ""
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
                full_reply += event.delta

        print("\n")
        conversation.append({"role": "assistant", "content": full_reply})
        log_exchange(user_input, full_reply)
