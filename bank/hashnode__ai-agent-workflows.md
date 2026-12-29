# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I started by chaining prompts together and calling it a workflow. It broke the first time the model returned a JSON array when I expected an object. After a few versions, I settled on a pattern that treats the LLM as one node in a directed graph, not the whole system.

Here is the structure I use, the tools I reach for, and where it still falls short.

## The pattern: plan, act, observe, correct

Every workflow I build follows the same four-step loop. I do not let the model improvise the sequence.

1. **Planner**: Takes the user goal and returns a list of discrete steps, each with a named tool and expected output.
2. **Executor**: Runs one step at a time. It calls an external tool—web search, database query, file write, API request—and records the raw result.
3. **Observer**: Checks the result against a success condition I define in advance (for example, "the response contains a valid URL" or "the CSV has exactly five columns").
4. **Corrector**: If the observer fails, it writes a specific error note and sends the step back to the executor. I cap this at three attempts per step before escalating to a human.

This loop keeps the model from drifting. The LLM never decides the overall order of operations; it only fills in the details inside each step.

## Tools and stack I actually use

I write these in Python. For orchestration, I use LangGraph because it lets me define edges between nodes and persist state between runs. For the model layer, I switch between OpenAI and Anthropic depending on which has better tool-calling reliability for the task, but the workflow code stays the same.

State lives in a SQLite database. Each run gets a `run_id`, and every node writes a row with:
- `step_name`
- `input_payload`
- `output_payload`
- `status` (pending, complete, failed)
- `attempt_number`

If a run crashes at step four of seven, I can resume from step four without replaying the first three. That matters because some steps cost real money or hit rate-limited APIs.

## A concrete example: research brief generator

I run a workflow that takes a topic and produces a sourced research brief.

- **Step 1 (Planner)**: The model outputs three search queries and the specific fact each query should answer.
- **Step 2 (Fetcher)**: A headless browser grabs the top two results per query and extracts the main text. I store the raw HTML and a cleaned text version.
- **Step 3 (Synthesizer)**: The model writes a 400-word brief using only the extracted text, with inline citations pointing to source URLs.
- **Step 4 (Reviewer)**: A second model pass checks every claim in the brief against the source text. If a claim lacks support, it flags the sentence and returns the brief to the synthesizer with a rewrite instruction.

I run this on a schedule with a cron trigger. The whole thing usually finishes in under two minutes and costs roughly $0.12 to $0.20 per run depending on topic length.

## Error handling and human handoff

I do not trust unattended agents with destructive actions. Anything that writes to a production database, sends email, or charges a credit card requires a human approval step. My workflow pauses, writes a pending record to SQLite, and sends me a Slack message with a diff of what the agent wants to do. I reply `approve` or `reject`, and the workflow continues or aborts.

For non-destructive steps, I use exponential backoff: first retry after two seconds, then eight, then thirty-two. If it still fails, the run is marked `dead` and I inspect the SQLite row the next morning
