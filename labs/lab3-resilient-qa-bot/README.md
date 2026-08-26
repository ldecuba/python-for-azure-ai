# Lab 3: Resilient Q&A Bot

**Draws on:** Modules 11, 12, 19 (auth, first Azure OpenAI call, retries)

**Goal:** A script that answers one question at a time from the command line, with retry logic that survives a rate limit or a dropped connection.

**Requirements:**
- Load your endpoint and deployment name from a `.env` file (borrow the pattern from Module 18 even though it's introduced later; you'll need it here).
- Wrap the API call in the `call_with_retry` pattern from Module 19.
- If all retries fail, print a friendly message instead of a stack trace.
- Log every question and answer to a text file with a timestamp.

**Stretch goal:** Add a `--model` command-line argument (use the `argparse` module) so you can switch deployments without editing the script.
