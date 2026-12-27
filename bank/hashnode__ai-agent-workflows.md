# AI agent workflows

# AI Agent Workflows

I have built a self‑contained AI agent workflow that extracts information, makes decisions, and produces output without manual steps. The system is written in Python and relies on LangChain for chaining, the OpenAI API for language calls, and the `requests` library for external HTTP interactions. Results are stored in a local SQLite database for later review.

**Core components**

- **Prompt definition** – I write a concise prompt that instructs the model to summarize a list of article titles. The prompt template contains a placeholder for the title list and limits the response to 350 tokens.
- **Chain construction** – Using LangChain's `SequentialChain`, I connect three agents: a data‑fetcher, a reasoning agent, and a formatter. Each agent receives the output of the previous step via explicit input variables.
- **Error handling** – I wrap every API call in a try/except block. If the OpenAI request returns a non‑200 status or the response contains fewer than 50 tokens, the workflow logs the error and retries up to three times before moving to the next item.
- **Resource tracking** – The script records the number of tokens consumed and the total cost (approximately $0.02 per 1,000 tokens) in a log file. A typical run processes 200 titles, using about 70,000 tokens and costing $1.40.

**Step‑by‑step workflow**

1. **Load the title list** – I read a CSV file that contains 200 article titles and store them in a Python list.
2. **Fetch supporting data** – The data‑fetcher agent sends each title to a custom scraper that returns a short excerpt (average 150 words). This step consumes roughly 0.5 seconds per title on a modest VM.
3. **Reasoning** – The reasoning agent receives the list of excerpts and the original prompt. It decides which titles merit deeper analysis and generates a short decision note (about 100 tokens).
4. **Formatting** – The formatter agent takes the decision notes and produces a JSON array with fields `title`, `summary`, and `priority`.
5. **Persist results** – The JSON array is appended to the SQLite database, and the log file is updated with token counts and cost.

**Concrete numbers**

- Tokens per title (excerpt + summary): ~500
- Total tokens per full run: ~70,000
- Average latency per title: 0.5 s
- Maximum concurrent agents: 5 (limited by API rate constraints)

**Limitation / trade‑off**

The workflow’s main trade‑off is the need for explicit error handling, which adds code complexity and can increase latency. If I relax the retry logic to improve speed, occasional failures may produce incomplete results, requiring manual correction. Balancing reliability against performance remains the key challenge.
