"""
Load/save logic for the deployment inventory, kept separate from main.py
so main.py only has to deal with the command-line interface.
"""

import json
import os

DATA_FILE = "deployments.json"


def load_deployments() -> list[dict]:
    """Return the list of deployments from DATA_FILE.

    TODO: if the file doesn't exist yet, return an empty list instead
    of raising FileNotFoundError.
    """
    raise NotImplementedError


def save_deployments(deployments: list[dict]) -> None:
    """Write the list of deployments back to DATA_FILE as JSON."""
    raise NotImplementedError
