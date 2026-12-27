# AI agent workflows

# Building Sustainable AI Agent Workflows

I first encountered the promise of autonomous AI agents a few years ago: a system that could take a goal, break it into steps, call the right tools, and deliver a result without me hovering over every prompt. What I actually built—and keep refining—is a lot more grounded. Below is the workflow pattern that has stayed useful across different models, data shapes, and project sizes. No buzzwords, just the concrete steps, tools, and trade-offs that matter when you’re the one debugging the output at 2 AM.

### 1. Start with a “single‑source-of-truth” prompt template
Every agent I build starts with a prompt file that never changes during runtime. It defines the agent’s role, the exact output format (JSON or structured text), and the guardrails for what counts as a successful run. I keep this template in version control alongside the code. When the model updates or I need to adjust behavior, I edit the template, not the execution logic.

**What this looks like in practice:**
```json
{
  "role": "Data research assistant",
  "output_format": {
    "summary": "string",
    "sources": ["URL"],
    "confidence": "0-100"
  },
  "guardrails": [
    "Never hallucinate source URLs",
    "If information is missing, return confidence < 50"
  ]
}
```
I’ve found that keeping the format strict (JSON schema validated at runtime) saves more time than any fancy few-shot prompting.

### 2. Break the goal into explicit, numbered steps
Rather than asking the agent to “go research X and write a report,” I list each sub-task as a separate invocation. Step 1: fetch sources. Step 2: summarize each source. Step 3: synthesize the summary into the final format. This approach makes it trivial to retry a single step without re-running the whole chain, and it lets me insert human review at any point.

**Typical step breakdown:**
1. **Search**: Use a search tool or API to retrieve top‑k results.
2. **Filter**: Remove anything that doesn’t match the query intent (simple keyword checks or a lightweight classifier).
3. **Summarize**: Prompt the model to condense each remaining source into 2‑3 sentences.
4. **Synthesize**: Combine the summaries into the requested output format.
5. **Validate**: Run the output against the JSON schema; if it fails, loop back to step 3 with a prompt correction.

### 3. Tool selection and integration
I keep the tool list minimal and purpose‑driven. Common tools in my workflows:
- **Web search** (Tavily, SerpAPI, or a custom RSS parser) for up‑to‑date information.
- **SQL/NoSQL queries** when the agent needs to enrich data from a database.
- **File system access** for reading CSVs, JSON logs, or generating output files.
- **Code execution** (sandboxed) for any calculations or data transformations that need to be exact.

Each tool has its own wrapper function with a single responsibility. If a tool fails, the workflow catches the error, logs the input that caused it, and either retries (with a max of 2 attempts) or moves to the next step with a “data missing” flag. This keeps the agent from getting stuck in an infinite retry loop.

### 4. State management without over‑engineering
I used to store every intermediate result in a database, but for most agent tasks a lightweight in‑memory dict or a JSON file per run is sufficient. I assign a unique run ID at the start, and every step writes its output to `runs/{run_id}/step_N.json`. This makes debugging a matter of opening the right file, and it
