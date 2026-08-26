"""
Lab 3: Resilient Q&A Bot
See README.md in this folder for the full brief.

Setup:
    pip install azure-ai-projects azure-identity openai python-dotenv
    Copy .env.example (in the repo root) to .env and fill in your values.

Run:
    python qa_bot.py
"""

import os
import time
import argparse
from datetime import datetime

from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from openai import RateLimitError, APIError

load_dotenv()

LOG_FILE = "qa_log.txt"


def get_client():
    project = AIProjectClient(
        endpoint=os.getenv("PROJECT_ENDPOINT"),
        credential=DefaultAzureCredential(),
    )
    return project.get_openai_client()


def call_with_retry(client, model: str, prompt: str, max_attempts: int = 3) -> str | None:
    """
    TODO:
    - Call client.responses.create(model=model, input=prompt) inside a try block.
    - On RateLimitError, wait `2 ** attempt` seconds and retry, up to max_attempts.
    - On any other APIError, print it and stop retrying.
    - Return None if every attempt fails.
    """
    raise NotImplementedError


def log_exchange(question: str, answer: str) -> None:
    """Append a timestamped question/answer pair to LOG_FILE."""
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now().isoformat()}] Q: {question}\nA: {answer}\n\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=os.getenv("MODEL_DEPLOYMENT", "gpt-4o-mini"))
    args = parser.parse_args()

    client = get_client()

    question = input("Ask a question: ")
    answer = call_with_retry(client, args.model, question)

    if answer:
        print(f"\n{answer}")
        log_exchange(question, answer)
    else:
        print("\nSorry, I couldn't get an answer right now. Try again shortly.")
