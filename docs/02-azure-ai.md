# Part 2: Azure AI with Python


This part assumes you have:

- An Azure subscription ([free trial available](https://azure.microsoft.com/free/))
- A **Microsoft Foundry** resource with at least one model deployed (for example `gpt-4o-mini`)
- The Azure CLI installed ([install guide](https://learn.microsoft.com/cli/azure/install-azure-cli))

If you don't have a Foundry project yet, create one at [ai.azure.com](https://ai.azure.com) and deploy a model from the model catalog before continuing.

---

### 11. Azure Setup and Authentication

Log in with the Azure CLI. The SDKs reuse this session by default through `DefaultAzureCredential`, so you avoid handling API keys in your code.

```bash
az login
az account show --query "{subscription:name, tenant:tenantId}" --output table
```

Install the packages you'll use throughout Part 2:

```bash
pip install azure-ai-projects azure-identity openai python-dotenv
```

Test that your credential works before writing any AI code:

```python
from azure.identity import DefaultAzureCredential

credential = DefaultAzureCredential()
token = credential.get_token("https://ai.azure.com/.default")
print("Token acquired, expires at:", token.expires_on)
```

If this fails, run `az login` again with the account that has the **Foundry User** role on your project. Without that role, every call in the rest of this course returns an authentication error.

**Exercise:** Run the token check above. If it fails, open the Azure portal, go to your Foundry resource, and check **Access control (IAM)** to confirm your account has a role assigned.

---

### 12. Your First Azure OpenAI Call

Find your resource endpoint in the Azure AI Foundry portal, under your project's **Overview** page. It looks like `https://<resource-name>.openai.azure.com`.

```python
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)

client = OpenAI(
    base_url="https://<resource-name>.openai.azure.com/openai/v1/",
    api_key=token_provider,
)

response = client.responses.create(
    model="gpt-4o-mini",  # your deployment name, not the base model name
    input="Explain what a Python virtual environment is in two sentences."
)

print(response.output_text)
```

Replace `<resource-name>` with your actual resource name and `gpt-4o-mini` with your deployment name. Deployment names are set when you deploy a model in the Foundry portal, and they can differ from the underlying model name.

This uses the OpenAI SDK against the Azure OpenAI `/openai/v1` endpoint directly. It's the fastest path when you only need chat completions or embeddings and don't need Foundry-specific features like agents or platform tools.

**Exercise:** Change the prompt to ask for a haiku about Python. Run it three times and compare the outputs.

---

### 13. Azure AI Foundry SDK

The Foundry SDK gives you one client for your whole project: models, connections, agents, and tracing, all through a single project endpoint instead of separate resource endpoints.

```bash
pip install "azure-ai-projects>=2.0.0"
```

Find your project endpoint in the Foundry portal Overview page. It looks like:
`https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project_endpoint = "https://<resource-name>.services.ai.azure.com/api/projects/<project-name>"

project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
)

openai_client = project.get_openai_client()

response = openai_client.responses.create(
    model="gpt-4o-mini",
    input="What are three practical uses of Python in IT operations?",
)

print(response.output_text)
```

`project.get_openai_client()` gives you an OpenAI-compatible client that's aware of your project's configuration, including tracing and content filters. Use the project client for setup tasks (listing connections, checking deployments) and the OpenAI-compatible client for the actual model calls.

List the models deployed in your project:

```python
for deployment in project.deployments.list():
    print(deployment.name, "-", deployment.model_name)
```

**Exercise:** List your project's deployments, then send a prompt to each one and compare response length and speed.

---

### 14. Prompt Engineering in Code

System instructions steer the model's behavior. Pass them alongside the user's input:

```python
response = openai_client.responses.create(
    model="gpt-4o-mini",
    instructions="You are a concise technical writer. Answer in three bullet points maximum.",
    input="What is Azure AI Foundry?",
)

print(response.output_text)
```

For multi-turn conversations, track message history yourself and pass it as structured input:

```python
conversation = [
    {"role": "user", "content": "My name is Lisandro. I work with Copilot Studio."},
]

response = openai_client.responses.create(
    model="gpt-4o-mini",
    input=conversation,
)

conversation.append({"role": "assistant", "content": response.output_text})
conversation.append({"role": "user", "content": "What did I say my name was?"})

response2 = openai_client.responses.create(
    model="gpt-4o-mini",
    input=conversation,
)

print(response2.output_text)  # Should reference "Lisandro"
```

The model has no memory between calls. Your script is responsible for sending the full conversation history each time.

**Exercise:** Build a 4-turn conversation where each user message references something from an earlier turn. Confirm the model tracks it correctly.

---

### 15. Streaming Responses

Streaming returns tokens as they're generated instead of waiting for the full response, which matters for anything user-facing.

```python
stream = openai_client.responses.create(
    model="gpt-4o-mini",
    input="Write a short paragraph about the history of Amsterdam.",
    stream=True,
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)

print()  # newline at the end
```

Each `delta` is a chunk of text. Printing with `end=""` and `flush=True` makes the output appear progressively in the terminal, similar to how ChatGPT renders text.

**Exercise:** Wrap the streaming call in a function `stream_prompt(prompt: str)` you can reuse for the rest of the course.

---

### 16. Function Calling / Tools

Function calling lets the model request that your code run a specific function, then it uses the result to finish its answer. This is how you connect a model to real data or actions.

```python
import json

def get_deployment_capacity(deployment_name: str) -> str:
    # In a real project, this would query the Azure Management API
    fake_data = {"gpt-4o-mini": 10, "gpt-4o": 5}
    capacity = fake_data.get(deployment_name, "unknown")
    return json.dumps({"deployment": deployment_name, "capacity_tpm": capacity})

tools = [
    {
        "type": "function",
        "name": "get_deployment_capacity",
        "description": "Get the tokens-per-minute capacity of an Azure OpenAI deployment",
        "parameters": {
            "type": "object",
            "properties": {
                "deployment_name": {"type": "string"}
            },
            "required": ["deployment_name"],
        },
    }
]

response = openai_client.responses.create(
    model="gpt-4o-mini",
    input="What's the capacity of my gpt-4o-mini deployment?",
    tools=tools,
)

for item in response.output:
    if item.type == "function_call" and item.name == "get_deployment_capacity":
        args = json.loads(item.arguments)
        result = get_deployment_capacity(**args)
        print("Function result:", result)
```

In a production script, you'd feed the function result back into a second `responses.create()` call so the model can turn the raw JSON into a natural-language answer. This is the foundation of every Azure AI agent that takes real actions instead of just generating text.

**Exercise:** Add a second function, `list_available_regions()`, that returns a hardcoded list of Azure regions. Ask the model a question that requires both functions.

---

### 17. Retrieval-Augmented Generation with Azure AI Search

RAG grounds model answers in your own documents instead of relying only on what the model learned during training. Azure AI Search stores and retrieves the relevant chunks; the model turns them into an answer.

```bash
pip install azure-search-documents
```

```python
from azure.search.documents import SearchClient
from azure.identity import DefaultAzureCredential

search_client = SearchClient(
    endpoint="https://<your-search-service>.search.windows.net",
    index_name="my-docs-index",
    credential=DefaultAzureCredential(),
)

query = "What is the refund policy?"
results = search_client.search(search_text=query, top=3)

context_chunks = [doc["content"] for doc in results]
context = "\n\n".join(context_chunks)

response = openai_client.responses.create(
    model="gpt-4o-mini",
    instructions="Answer using only the provided context. If the answer isn't in the context, say so.",
    input=f"Context:\n{context}\n\nQuestion: {query}",
)

print(response.output_text)
```

Setting up the search index itself, chunking documents, generating embeddings, uploading vectors, is a course on its own. What matters here is the pattern: retrieve relevant text first, then hand it to the model as context. This cuts down on made-up answers because the model works from real source material instead of guessing.

**Exercise:** If you have an Azure AI Search index available, run this against it. If not, replace `context_chunks` with three hardcoded sentences and confirm the model only answers from those sentences.

---

### 18. Secrets and Configuration

Never hardcode endpoints, keys, or connection strings in a script you'll push to GitHub. Use a `.env` file locally and Azure Key Vault in production.

```bash
pip install python-dotenv
```

```
# .env
PROJECT_ENDPOINT=https://myresource.services.ai.azure.com/api/projects/myproject
MODEL_DEPLOYMENT=gpt-4o-mini
```

```python
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("PROJECT_ENDPOINT")
deployment = os.getenv("MODEL_DEPLOYMENT")

print(f"Using {deployment} at {endpoint}")
```

Add `.env` to `.gitignore` before your first commit:

```
# .gitignore
.venv/
.env
__pycache__/
*.pyc
```

For production workloads, pull secrets from Azure Key Vault instead of a local file:

```python
from azure.keyvault.secrets import SecretClient
from azure.identity import DefaultAzureCredential

vault_client = SecretClient(
    vault_url="https://my-keyvault.vault.azure.net",
    credential=DefaultAzureCredential(),
)

api_key = vault_client.get_secret("openai-api-key").value
```

**Exercise:** Move the endpoint from the code you wrote in Module 13 into a `.env` file. Confirm the script still runs after the change.

---

### 19. Error Handling and Retries for AI Calls

API calls fail: rate limits, timeouts, temporary service issues. Wrap calls in error handling and back off before retrying.

```python
import time
from openai import RateLimitError, APIError

def call_with_retry(prompt: str, max_attempts: int = 3):
    for attempt in range(1, max_attempts + 1):
        try:
            response = openai_client.responses.create(
                model="gpt-4o-mini",
                input=prompt,
            )
            return response.output_text
        except RateLimitError:
            wait = 2 ** attempt  # 2s, 4s, 8s
            print(f"Rate limited. Waiting {wait}s before retry {attempt}/{max_attempts}")
            time.sleep(wait)
        except APIError as e:
            print(f"API error: {e}")
            break
    return None

result = call_with_retry("Summarize what retrieval-augmented generation is.")
print(result)
```

Exponential backoff (`2 ** attempt`) spaces out retries so you don't hammer a service that's already struggling. For production systems handling real traffic, use the `tenacity` library instead of writing this by hand:

```bash
pip install tenacity
```

```python
from tenacity import retry, wait_exponential, stop_after_attempt

@retry(wait=wait_exponential(multiplier=1, min=2, max=10), stop=stop_after_attempt(3))
def call_model(prompt: str):
    return openai_client.responses.create(model="gpt-4o-mini", input=prompt).output_text
```

**Exercise:** Force a failure by setting the model name to something invalid, then confirm your retry logic catches it without crashing the script.

---

### 20. Final Project: A Command-Line AI Assistant

Combine everything from Part 2 into one script: configuration from `.env`, a persistent conversation, streaming output, and retry handling.

```python
import os
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

load_dotenv()

project = AIProjectClient(
    endpoint=os.getenv("PROJECT_ENDPOINT"),
    credential=DefaultAzureCredential(),
)
openai_client = project.get_openai_client()
model = os.getenv("MODEL_DEPLOYMENT", "gpt-4o-mini")

conversation = []

print("Azure AI Assistant. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        break

    conversation.append({"role": "user", "content": user_input})

    print("Assistant: ", end="", flush=True)
    stream = openai_client.responses.create(
        model=model,
        input=conversation,
        stream=True,
    )

    full_reply = ""
    for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)
            full_reply += event.delta

    print("\n")
    conversation.append({"role": "assistant", "content": full_reply})
```

Save this as `assistant.py` and run it with `python assistant.py`. Every response streams in real time, and the conversation persists until you type `exit`.

**Extend it:**
- Add the retry wrapper from Module 19 around the streaming call.
- Add one function tool from Module 16 (for example, a function that returns the current date).
- Log each exchange to a JSON file using the technique from Module 7.
