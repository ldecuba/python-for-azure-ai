"""
Lab 2: Deployment Inventory Tool
See README.md in this folder for the full brief.

Usage:
    python main.py add <name> <model> <region> <capacity>
    python main.py list
    python main.py remove <name>
"""

import sys
from storage import load_deployments, save_deployments


def add_deployment(name: str, model: str, region: str, capacity: int) -> None:
    deployments = load_deployments()
    # TODO: append a new dict to `deployments` and save it back.
    raise NotImplementedError


def list_deployments() -> None:
    deployments = load_deployments()
    if not deployments:
        print("No deployments recorded yet.")
        return
    for d in deployments:
        print(f"{d['name']:15} {d['model']:15} {d['region']:12} capacity={d['capacity']}")


def remove_deployment(name: str) -> None:
    deployments = load_deployments()
    # TODO: filter out the deployment matching `name` and save the result.
    raise NotImplementedError


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py [add|list|remove] ...")
        sys.exit(1)

    action = sys.argv[1]

    if action == "add" and len(sys.argv) == 6:
        add_deployment(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]))
    elif action == "list":
        list_deployments()
    elif action == "remove" and len(sys.argv) == 3:
        remove_deployment(sys.argv[2])
    else:
        print("Usage:")
        print("  python main.py add <name> <model> <region> <capacity>")
        print("  python main.py list")
        print("  python main.py remove <name>")

    # STRETCH: add a `total-capacity` action that sums the capacity field.
