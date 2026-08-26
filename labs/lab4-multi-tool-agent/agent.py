"""
Lab 4: Multi-Tool Azure Helper Agent
See README.md in this folder for the full brief.

Setup:
    pip install azure-ai-projects azure-identity openai python-dotenv

Run:
    python agent.py
"""

import os
import json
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


# --- Fake tool functions -----------------------------------------------

def get_deployment_capacity(deployment_name: str) -> str:
    fake_data = {"gpt-4o-mini": 10, "gpt-4o": 5}
    capacity = fake_data.get(deployment_name, "unknown")
    return json.dumps({"deployment": deployment_name, "capacity_tpm": capacity})


def get_monthly_spend(resource_name: str) -> str:
    # TODO: return fake monthly spend for a resource, similar shape to the function above.
    raise NotImplementedError


def list_available_regions() -> str:
    # TODO: return a fake hardcoded list of Azure regions with availability, as JSON.
    raise NotImplementedError


TOOLS = [
    {
        "type": "function",
        "name": "get_deployment_capacity",
        "description": "Get the tokens-per-minute capacity of an Azure OpenAI deployment",
        "parameters": {
            "type": "object",
            "properties": {"deployment_name": {"type": "string"}},
            "required": ["deployment_name"],
        },
    },
    # TODO: add tool schemas for get_monthly_spend and list_available_regions
]

FUNCTIONS = {
    "get_deployment_capacity": get_deployment_capacity,
    # TODO: register the other two functions here
}


def ask(question: str) -> str:
    """
    TODO:
    - Call client.responses.create() with `question` as input, TOOLS as tools,
      and instructions telling the model to only answer from function results.
    - Loop through response.output looking for function_call items.
    - For each one, run the matching function from FUNCTIONS with json.loads(item.arguments).
    - Feed the function result back into a second responses.create() call so the
      model can turn it into a natural-language answer.
    - Return the final text.
    """
    raise NotImplementedError


if __name__ == "__main__":
    print(ask("Which region has capacity, and what's the deployment costing me there?"))
