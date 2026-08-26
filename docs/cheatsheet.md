# The Ultimate Python + Azure AI Cheat Sheet


Quick reference for everything in this course. Bookmark this section; you won't need the rest once the concepts stick.

### Python Syntax

```python
# Variables & types
x = 5; y = 3.14; s = "text"; b = True; n = None
type(x)                          # check type
f"{x} items"                     # f-string

# Control flow
if x > 0: ...
elif x == 0: ...
else: ...

for item in iterable: ...
for i in range(10): ...          # 0-9
while condition: ...
break / continue

# Functions
def f(a, b=10, *args, **kwargs) -> int:
    return a + b

lambda x: x * 2                  # anonymous function

# Data structures
lst = [1, 2, 3]                  # list — ordered, mutable
lst.append(4); lst[0]; lst[-1]; lst[1:3]
d = {"key": "value"}             # dict
d["key"]; d.get("key", "default"); d.keys(); d.values(); d.items()
t = (1, 2)                       # tuple — immutable
st = {1, 2, 3}                   # set — unique values

[x**2 for x in range(5)]                    # list comprehension
{k: v for k, v in d.items() if v}           # dict comprehension

# Error handling
try:
    ...
except SpecificError as e:
    ...
except Exception as e:
    ...
finally:
    ...
raise ValueError("message")

# Files
with open("file.txt", "r") as f:
    content = f.read()
with open("file.txt", "w") as f:
    f.write("text")

import json
json.dump(data, open("f.json", "w"), indent=2)
data = json.load(open("f.json"))

# Classes
class Foo:
    def __init__(self, x):
        self.x = x
    def method(self):
        return self.x

class Bar(Foo):                  # inheritance
    def __init__(self, x, y):
        super().__init__(x)
        self.y = y

# Async
import asyncio
async def f():
    await asyncio.sleep(1)
asyncio.run(f())
await asyncio.gather(f(), f())   # run concurrently
```

### Terminal / Environment

| Command | What it does |
|---|---|
| `python --version` | Check installed Python version |
| `python -m venv .venv` | Create a virtual environment |
| `.venv\Scripts\activate` | Activate venv (Windows) |
| `source .venv/bin/activate` | Activate venv (macOS/Linux) |
| `pip install <package>` | Install a package into the active venv |
| `pip freeze > requirements.txt` | Save installed packages to a file |
| `pip install -r requirements.txt` | Install from a requirements file |
| `pip list` | List installed packages |

### Azure CLI

| Command | What it does |
|---|---|
| `az login` | Sign in interactively |
| `az account show` | Show the active subscription and tenant |
| `az account set --subscription <id>` | Switch active subscription |
| `az account get-access-token --resource https://ai.azure.com` | Confirm a token can be issued |
| `az cognitiveservices account deployment show` | Check a model deployment's status |

### Azure AI Foundry / OpenAI SDK

```python
# Install
pip install azure-ai-projects azure-identity openai python-dotenv

# Authenticate
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(credential, "https://ai.azure.com/.default")

# Foundry project client (recommended entry point)
from azure.ai.projects import AIProjectClient
project = AIProjectClient(endpoint=PROJECT_ENDPOINT, credential=credential)
openai_client = project.get_openai_client()

# Direct Azure OpenAI client (no Foundry project needed)
from openai import OpenAI
client = OpenAI(base_url="https://<resource>.openai.azure.com/openai/v1/", api_key=token_provider)

# Basic call
response = openai_client.responses.create(model="<deployment-name>", input="prompt text")
print(response.output_text)

# With system instructions
openai_client.responses.create(model="...", instructions="Be concise.", input="...")

# Multi-turn (you track history manually)
conversation = [{"role": "user", "content": "..."}]
conversation.append({"role": "assistant", "content": response.output_text})

# Streaming
stream = openai_client.responses.create(model="...", input="...", stream=True)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)

# Function calling
tools = [{"type": "function", "name": "...", "description": "...", "parameters": {...}}]
response = openai_client.responses.create(model="...", input="...", tools=tools)
for item in response.output:
    if item.type == "function_call":
        ...  # run item.name with json.loads(item.arguments)

# List deployments in a project
for d in project.deployments.list():
    print(d.name, d.model_name)
```

### Troubleshooting Quick Reference

| Symptom | Likely cause | Fix |
|---|---|---|
| `DefaultAzureCredential failed to retrieve a token` | Not logged in, or wrong tenant | Run `az login`; verify with `az account show` |
| `403` / permission denied on a Foundry call | Missing RBAC role | Assign yourself **Foundry User** on the project in the portal under Access control (IAM) |
| `404 Not Found` on a project or resource call | Wrong endpoint format | Confirm it matches `https://<resource>.services.ai.azure.com/api/projects/<project>` |
| `ModuleNotFoundError` after install | Package installed outside the active venv | Activate the venv first, then reinstall |
| Model responds but ignores your instructions | Instructions and input mixed together | Keep system guidance in `instructions`, not folded into `input` |
| Retry logic loops forever | No `stop_after_attempt` limit | Always cap retries; never retry indefinitely on a paid API |
| `KeyError` on a dict lookup | Key doesn't exist | Use `.get(key, default)` instead of `dict[key]` when the key might be missing |
