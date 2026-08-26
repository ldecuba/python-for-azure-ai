"""
Lab 5: Mini RAG over Local Notes
See README.md in this folder for the full brief.

Three sample .txt files are already in the notes/ folder so you can
run this immediately. Replace them with your own notes if you like.

Setup:
    pip install azure-ai-projects azure-identity openai python-dotenv

Run:
    python rag.py
"""

import os
import glob
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

load_dotenv()

project = AIProjectClient(
    endpoint=os.getenv("PROJECT_ENDPOINT"),
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()
MODEL = os.getenv("MODEL_DEPLOYMENT", "gpt-4o-mini")


def load_notes(folder: str = "notes") -> dict[str, str]:
    """Return {filename: content} for every .txt file in `folder`."""
    notes = {}
    for path in glob.glob(os.path.join(folder, "*.txt")):
        with open(path, "r") as f:
            notes[os.path.basename(path)] = f.read()
    return notes


def find_best_match(question: str, notes: dict[str, str]) -> tuple[str, str] | None:
    """
    TODO: return the (filename, content) pair whose content shares the most
    keywords with `question`. A simple approach:
    - Lowercase and split the question into words.
    - Count how many of those words appear in each note's content.
    - Return the note with the highest count, or None if the best count is 0.
    """
    raise NotImplementedError


def answer(question: str) -> str:
    notes = load_notes()
    match = find_best_match(question, notes)

    if match is None:
        return "I don't have any notes covering that topic."

    filename, content = match
    response = client.responses.create(
        model=MODEL,
        instructions="Answer using only the provided context. If the answer isn't in the context, say so.",
        input=f"Context (from {filename}):\n{content}\n\nQuestion: {question}",
    )
    return response.output_text


if __name__ == "__main__":
    print(answer("How many vacation days do I get per year?"))
    print()
    print(answer("Do I need a receipt for a 20 EUR lunch?"))

    # STRETCH: replace find_best_match's keyword counting with
    # client.embeddings.create() + cosine similarity.
