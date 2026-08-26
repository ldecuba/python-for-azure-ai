# Lab 6: Assistant with Persistent Logging

**Draws on:** Module 20 plus everything before it

**Goal:** Extend the final project's CLI assistant into something you'd actually keep using.

**Requirements:**
- Every exchange (question, answer, timestamp, token count if available) gets appended to a JSON Lines file (`log.jsonl`, one JSON object per line).
- On startup, print a one-line summary of the last session ("Last used: 3 exchanges, 2 hours ago").
- Add a `/reset` command inside the chat loop that clears the in-memory conversation without closing the script.
- Wrap the streaming call in retry logic so a dropped connection mid-stream doesn't kill the session.

**Stretch goal:** Add a `/save <filename>` command that exports the current conversation to a Markdown file, formatted with `**You:**` and `**Assistant:**` labels.
