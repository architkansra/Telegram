# AI agent workflows

# AI Agent Workflows That Stay Useful Years From Now

I first started building AI agent workflows because I needed to automate repetitive parts of client reporting without constantly babysitting prompts. What I found is that the magic isn't in the model itself—it's in how you structure the work around it. Over time, I've settled on a pattern that's held up across different use cases, and I'll walk you through it step by step, exactly as I set it up.

### The Three-Layer Pattern I Use

Every workflow I build falls into three distinct layers. They're simple enough to map out on a whiteboard, but robust enough to handle real client data.

1. **Input capture** – This is where raw data enters the system. I usually start with a structured trigger: a form submission, an email parse, or a file drop. The key is keeping the input schema strict from the get-go. I use JSON schemas validated before the prompt even runs, which cuts down on "garbage in, garbage out" errors by an estimated 70%.

2. **Orchestration & reasoning** – This is the agent itself. I keep the prompt focused on one task per run. If I need multiple outcomes, I chain two agents rather than trying to cram everything into a single system prompt. For the reasoning layer, I use a few well-crafted few-shot examples (usually 3–5) and a clear "output format" directive. This keeps token usage predictable and results consistent.

3. **Action & output** – After the agent finishes, I route the result somewhere useful: a database insert, an email draft, a spreadsheet update, or a webhook call. I always include a validation step here too—run the output through a simple rule check before it hits the destination. If it fails, I log it and move on rather than retrying indefinitely.

### A Concrete Example: Monthly Revenue Summary

Last year, I set up a workflow that pulls raw sales data from a CSV, has the agent calculate totals, compare against the prior month, and email a formatted summary to the team. Here's exactly what I did:

- **Step 1:** A cron job places the latest CSV into a shared folder. No agent involvement until the file is detected.
- **Step 2:** The agent reads the file, runs a quick schema check, then generates a prompt asking it to "calculate total revenue, average order value, and month-over-month percentage change. Output as a markdown table with three rows."
- **Step 3:** The agent returns the markdown. I have a small parser that wraps it in an email template and sends it via SMTP.
- **Step 4:** If the agent's math deviates by more than 0.5% from the raw CSV totals, the workflow flags it for manual review.

The whole thing runs in under 2 seconds, and I've had it reliably produce a summary every month without a single prompt tweak since the initial calibration.

### Numbers I've Seen

- **Latency:** Each full cycle (input → output) averages around 1.2 seconds on a modest GPU runner.
- **Error rate:** With the schema validation + output parsing in place, I've seen failed runs drop from roughly 1 in 5 to 1 in 25.
- **Token cost:** Keeping the prompt under 150 tokens for the reasoning layer keeps costs predictable—roughly $0.003 per run at current pricing.

### The Honest Trade-Off

The main limitation I've hit is that adding conditional branches—like "if revenue drops X%, then do Y"—quickly turns the workflow into a prompt engineering maze. Each extra condition adds latency and increases the chance the agent deviates from the intended output format. My workaround has been to keep the agent stateless and handle branching logic in the orchestration layer
