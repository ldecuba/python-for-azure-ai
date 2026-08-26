"""
Lab 1: Deployment Cost Calculator
See README.md in this folder for the full brief.

Run: python starter.py
"""

# TODO: fill in realistic per-1000-token prices for at least 3 models.
# Format: {"model-name": {"input": price_per_1k, "output": price_per_1k}}
PRICES = {
    "gpt-4o-mini": {"input": 0.00015, "output": 0.0006},
    "gpt-4o": {"input": 0.0025, "output": 0.01},
    # TODO: add a third model
}


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    """Return the estimated dollar cost for a given usage amount.

    TODO:
    - Look up the model in PRICES.
    - If it's not there, raise a ValueError with a clear message
      instead of letting a KeyError bubble up.
    - Cost = (input_tokens / 1000 * input_price) + (output_tokens / 1000 * output_price)
    """
    raise NotImplementedError


def print_report(model: str, input_tokens: int, output_tokens: int) -> None:
    """Print a one-line formatted report for a usage scenario."""
    try:
        cost = estimate_cost(model, input_tokens, output_tokens)
        print(f"{model:15} | {input_tokens:>8} in / {output_tokens:>7} out | ${cost:.4f}")
    except ValueError as e:
        print(f"{model:15} | ERROR: {e}")


if __name__ == "__main__":
    scenarios = [
        ("gpt-4o-mini", 5_000, 1_000),    # light
        ("gpt-4o-mini", 50_000, 10_000),  # medium
        ("gpt-4o", 200_000, 40_000),      # heavy
        ("unknown-model", 1_000, 100),    # should error cleanly
    ]

    print("Deployment Cost Report")
    print("-" * 50)
    for model, in_tokens, out_tokens in scenarios:
        print_report(model, in_tokens, out_tokens)

    # STRETCH: replace `scenarios` above with rows read from a CSV file.
