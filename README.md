# Python for Azure AI: A Complete Beginner's Course

A hands-on course that takes you from zero Python knowledge to calling Azure AI models in your own scripts. Part 1 covers core Python. Part 2 applies it directly to Azure AI Foundry, Azure OpenAI, and Azure AI Search. Six practice labs and a full cheat sheet round it out.

## How the repo is organized

```
python-for-azure-ai/
├── docs/
│   ├── 01-python-fundamentals.md   # Modules 1-10
│   ├── 02-azure-ai.md              # Modules 11-20
│   └── cheatsheet.md               # Quick reference for everything
├── labs/
│   ├── lab1-deployment-cost-calculator/
│   ├── lab2-deployment-inventory/
│   ├── lab3-resilient-qa-bot/
│   ├── lab4-multi-tool-agent/
│   ├── lab5-mini-rag/
│   └── lab6-persistent-assistant/
├── requirements.txt
├── .env.example
└── .gitignore
```

Each lab folder has its own `README.md` with the brief and a starter script with `TODO` markers and `raise NotImplementedError` where you fill in the logic. Read the matching course module first, then build the lab.

## Getting started

```bash
git clone <your-fork-url>
cd python-for-azure-ai
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

For Part 2 and the labs, you'll also need:

- An Azure subscription ([free trial available](https://azure.microsoft.com/free/))
- A Microsoft Foundry resource with at least one model deployed (for example `gpt-4o-mini`)
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) installed, then run `az login`

Copy `.env.example` to `.env` and fill in your own endpoint and deployment name:

```bash
cp .env.example .env
```

## Where to start

1. Read [`docs/01-python-fundamentals.md`](docs/01-python-fundamentals.md) if you're new to Python. Skip ahead if you already know the basics.
2. Read [`docs/02-azure-ai.md`](docs/02-azure-ai.md) for the Azure OpenAI and Azure AI Foundry SDK modules.
3. Work through the labs in [`labs/`](labs/) in order. Each one builds on skills from the previous.
4. Keep [`docs/cheatsheet.md`](docs/cheatsheet.md) open in a tab while you work. It covers Python syntax, terminal commands, Azure CLI, and the Foundry SDK in one page.

## Troubleshooting

If authentication fails anywhere in this course, it's almost always one of two things:

- You're not logged into the right tenant. Run `az account show` to check, `az login` to fix it.
- Your account doesn't have the **Foundry User** role on the project. Check the Azure portal under your Foundry resource's **Access control (IAM)**.

The full troubleshooting table is in [`docs/cheatsheet.md`](docs/cheatsheet.md#troubleshooting-quick-reference).
