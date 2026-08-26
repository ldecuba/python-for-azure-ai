# Part 1: Python Fundamentals


### 1. Setup

Install Python 3.11 or later from [python.org](https://www.python.org/downloads/). During installation on Windows, check "Add python.exe to PATH".

Verify it works:

```bash
python --version
# Python 3.12.4
```

Use [VS Code](https://code.visualstudio.com/) with the Python extension as your editor. It gives you autocomplete, debugging, and inline error checking, all of which matter once you start calling APIs.

Create a project folder and open a terminal in it:

```bash
mkdir python-azure-ai-course
cd python-azure-ai-course
```

**Exercise:** Create a file called `hello.py` with this line, then run it with `python hello.py`.

```python
print("Environment ready")
```

---

### 2. Variables and Data Types

A variable is a name that points to a value. Python figures out the type on its own.

```python
name = "Lisandro"        # str
age = 34                 # int
rate = 19.5              # float
is_active = True         # bool
nothing = None           # NoneType
```

Check a type with `type()`:

```python
print(type(rate))  # <class 'float'>
```

**f-strings** are the standard way to build strings with variables inside them:

```python
name = "Amsterdam"
temperature = 18
print(f"It's {temperature}°C in {name} today.")
# It's 18°C in Amsterdam today.
```

Common conversions:

```python
str(42)        # "42"
int("42")      # 42
float("3.14")  # 3.14
int(3.9)       # 3 (truncates, doesn't round)
```

**Exercise:** Store your name, age, and city in three variables. Print a single sentence with all three using an f-string.

---

### 3. Control Flow

**if / elif / else** runs code based on a condition:

```python
score = 72

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(grade)  # C
```

Python uses indentation, not curly braces, to mark code blocks. Four spaces per level is the standard.

**for loops** iterate over a sequence:

```python
for i in range(5):
    print(i)  # 0 1 2 3 4

fruits = ["apple", "pear", "fig"]
for fruit in fruits:
    print(fruit.upper())
```

**while loops** run until a condition is false:

```python
count = 0
while count < 3:
    print(f"Attempt {count + 1}")
    count += 1
```

`break` exits a loop early. `continue` skips to the next iteration.

```python
for n in range(10):
    if n == 5:
        break
    if n % 2 == 0:
        continue
    print(n)  # 1 3
```

**Exercise:** Write a loop that prints the numbers 1 to 20, but replaces multiples of 3 with "Fizz" and multiples of 5 with "Buzz".

---

### 4. Functions

A function packages reusable logic under a name.

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Lisandro"))               # Hello, Lisandro!
print(greet("Lisandro", "Goedemorgen"))  # Goedemorgen, Lisandro!
```

`greeting="Hello"` is a default parameter. It's used when the caller doesn't provide one.

Functions can accept a variable number of arguments:

```python
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4))  # 10
```

**Type hints** aren't enforced at runtime, but they document intent and let your editor catch mistakes:

```python
def add(a: int, b: int) -> int:
    return a + b
```

**Exercise:** Write a function `celsius_to_fahrenheit(c: float) -> float` that converts a temperature. Formula: `f = c * 9/5 + 32`.

---

### 5. Data Structures

**Lists** are ordered and mutable:

```python
models = ["gpt-4o", "gpt-4o-mini", "o1"]
models.append("gpt-5")
print(models[0])       # gpt-4o
print(models[-1])      # gpt-5
print(len(models))     # 4
print(models[1:3])     # ['gpt-4o-mini', 'o1']
```

**Dictionaries** map keys to values, which is exactly what you'll use for API request and response bodies:

```python
deployment = {
    "name": "gpt-4o-mini",
    "region": "westeurope",
    "capacity": 10
}

print(deployment["name"])           # gpt-4o-mini
print(deployment.get("sla", "n/a")) # n/a (key doesn't exist, no crash)

deployment["capacity"] = 20  # update
```

**Tuples** are like lists but immutable, useful for fixed groupings:

```python
coordinates = (52.3676, 4.9041)  # Amsterdam
```

**Sets** hold unique values only:

```python
regions = {"westeurope", "northeurope", "westeurope"}
print(regions)  # {'westeurope', 'northeurope'}
```

**List comprehensions** build a list in one line, and you'll see this pattern constantly in Azure SDK code that processes API results:

```python
names = [d["name"] for d in [deployment]]
uppercase_models = [m.upper() for m in models if "gpt" in m]
```

**Exercise:** Given `prices = {"gpt-4o": 5.00, "gpt-4o-mini": 0.15, "o1": 15.00}`, write a list comprehension that returns only the model names priced under $1.

---

### 6. Error Handling

Wrap risky code in `try/except` so one failure doesn't crash your whole script. This becomes essential once you're calling external APIs that can time out or reject a request.

```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Math error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print("No errors occurred")
finally:
    print("This always runs")
```

Catch specific exceptions before generic ones. `except Exception` alone hides bugs you'd want to know about.

Raise your own exceptions when input is invalid:

```python
def set_temperature(value: float):
    if not 0 <= value <= 2:
        raise ValueError("Temperature must be between 0 and 2")
    return value
```

**Exercise:** Write a function that divides two numbers and returns `None` with a printed warning instead of crashing when the divisor is zero.

---

### 7. Working with Files

Use `with open(...)` so the file closes automatically, even if an error occurs:

```python
# Write
with open("notes.txt", "w") as f:
    f.write("First line\n")
    f.write("Second line\n")

# Read
with open("notes.txt", "r") as f:
    content = f.read()
    print(content)

# Read line by line
with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())
```

**JSON** is the format you'll use most with Azure APIs: request bodies, response bodies, config files.

```python
import json

config = {"endpoint": "https://myresource.openai.azure.com", "api_version": "2024-10-21"}

with open("config.json", "w") as f:
    json.dump(config, f, indent=2)

with open("config.json", "r") as f:
    loaded = json.load(f)
    print(loaded["endpoint"])
```

**Exercise:** Write a Python dictionary with three key-value pairs to a JSON file, then read it back and print one value.

---

### 8. Modules, Packages, and Virtual Environments

A module is a `.py` file you can import. A package is a folder of modules.

```python
# math_utils.py
def square(n):
    return n * n
```

```python
# main.py
from math_utils import square
print(square(4))  # 16
```

Python ships with a standard library. Import what you need:

```python
import os
import datetime
import random

print(os.getcwd())                    # current directory
print(datetime.datetime.now())        # current timestamp
print(random.randint(1, 100))         # random int
```

**Virtual environments** isolate your project's dependencies from your system Python. Use one for every project, including this course.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install requests
pip freeze > requirements.txt
```

Once activated, `pip install` puts packages inside `.venv` instead of system-wide. Add `.venv/` to a `.gitignore` file before you commit anything to GitHub.

**Exercise:** Create a virtual environment, activate it, and install the `requests` package. Confirm it installed with `pip list`.

---

### 9. Classes and Objects

A class is a blueprint for objects that bundle data and behavior together.

```python
class AIModel:
    def __init__(self, name: str, max_tokens: int):
        self.name = name
        self.max_tokens = max_tokens

    def describe(self) -> str:
        return f"{self.name} (max {self.max_tokens} tokens)"

gpt4o = AIModel("gpt-4o", 128000)
print(gpt4o.describe())  # gpt-4o (max 128000 tokens)
```

`__init__` runs when you create an instance. `self` refers to the specific instance being created or used.

Inheritance lets one class extend another:

```python
class ChatModel(AIModel):
    def __init__(self, name: str, max_tokens: int, supports_vision: bool):
        super().__init__(name, max_tokens)
        self.supports_vision = supports_vision

vision_model = ChatModel("gpt-4o", 128000, supports_vision=True)
print(vision_model.supports_vision)  # True
```

You'll rarely write classes like this from scratch when using Azure SDKs. Instead, you'll instantiate SDK classes such as `AIProjectClient` and call methods on them. Understanding the pattern above tells you what's happening under the hood.

**Exercise:** Create a class `Deployment` with `name`, `model`, and `region` attributes and a method `summary()` that returns a formatted string.

---

### 10. Async Basics

Azure SDKs offer async clients for I/O-heavy work like calling APIs. Async lets your program handle other tasks while waiting on a network response instead of blocking.

```python
import asyncio

async def fetch_data(delay: int, label: str):
    print(f"Starting {label}")
    await asyncio.sleep(delay)  # simulates a network call
    print(f"Finished {label}")
    return f"{label} result"

async def main():
    results = await asyncio.gather(
        fetch_data(2, "task A"),
        fetch_data(1, "task B"),
    )
    print(results)

asyncio.run(main())
```

`task B` finishes first even though it's called second, because both run concurrently while waiting. You'll see this pattern later with `AsyncAIProjectClient` in the Azure AI Foundry SDK, useful when your script calls a model multiple times in parallel.

For this course, synchronous code is enough. Async matters once you build a production service handling multiple requests at once.

**Exercise:** Adapt the example above to run three fake fetches with delays of 3, 1, and 2 seconds. Confirm the print order matches the delays, not the call order.
