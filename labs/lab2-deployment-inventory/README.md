# Lab 2: Deployment Inventory Tool

**Draws on:** Modules 5, 7, 8 (data structures, files, modules)

**Goal:** A command-line tool that tracks your Azure AI deployments in a local JSON file, since not everyone has the Azure Management SDK set up yet.

**Requirements:**
- Store deployments as a list of dictionaries: `{"name": ..., "model": ..., "region": ..., "capacity": ...}`.
- Load the list from `deployments.json` on startup. If the file doesn't exist, start with an empty list.
- Support three actions from the command line: `add`, `list`, `remove`.
- Save back to `deployments.json` after every change.
- Split the load/save logic into its own module, `storage.py`, and import it into your main script.

**Stretch goal:** Add a `total-capacity` action that sums the `capacity` field across all deployments and prints it.
