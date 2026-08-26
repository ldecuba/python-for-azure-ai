# Lab 4: Multi-Tool Azure Helper Agent

**Draws on:** Modules 14, 16 (prompt engineering, function calling)

**Goal:** An agent that answers questions about a small fake Azure environment using function calling, not by making things up.

**Requirements:**
- Write at least three Python functions: one that returns fake deployment capacity, one that returns fake monthly spend by resource, one that returns a fake list of regions with availability.
- Register all three as tools in your `responses.create()` call.
- Set clear `instructions` telling the model to only answer from function results and to say "I don't know" if no function covers the question.
- Test it with a question that needs two functions in the same answer (for example: "Which region has capacity, and what's the deployment costing me there?").

**Stretch goal:** Make the "spend" function occasionally raise an exception, and confirm your agent handles it without crashing the whole conversation.
