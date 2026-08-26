# Lab 5: Mini RAG over Local Notes

**Draws on:** Modules 7, 17 (files, RAG)

**Goal:** A basic retrieval-augmented answer system that works without an Azure AI Search resource, so you can practice the RAG pattern before paying for one.

**Requirements:**
- Create 5-10 short `.txt` files in a `notes/` folder, each covering a different topic (pick anything: your own project notes work well).
- Write a function that loads all files and does a simple keyword match against the user's question to pick the most relevant one or two files.
- Pass the matched file content as context to the model, with instructions to answer only from that context.
- If no file matches well, tell the user instead of guessing.

**Stretch goal:** Replace the keyword match with real embeddings using `client.embeddings.create()`, and pick the most relevant file by cosine similarity instead of keyword overlap.
