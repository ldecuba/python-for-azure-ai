# Lab 1: Deployment Cost Calculator

**Draws on:** Modules 2-6 (variables, control flow, functions, data structures, error handling)

**Goal:** A script that estimates the monthly cost of an Azure OpenAI deployment from token usage.

**Requirements:**
- A dictionary of per-1000-token prices for at least three models (use realistic figures, or the ones from Module 5's exercise).
- A function `estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float` that looks up the price and returns a dollar amount.
- Handle a model name that isn't in your price dictionary by raising a clear error instead of crashing with a `KeyError`.
- Print a formatted report for three different usage scenarios (light, medium, heavy).

**Stretch goal:** Read the usage scenarios from a CSV file (`model,input_tokens,output_tokens` per row) instead of hardcoding them.
