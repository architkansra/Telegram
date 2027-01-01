# AI agent workflows

# How I Run AI Agent Workflows Without Supervision

I spent three hours watching an agent loop itself into a $12 API bill because I forgot to cap the iteration count. The task was simple: scrape a list of URLs, summarize each page, and email me the results. Instead, the agent re-read the same page eight times, changed its mind about the summary format twice, and never sent the email. That failure taught me how I build AI agent workflows now.

An AI agent workflow is not just a prompt with a model attached. It is a sequence of deterministic steps where a large language model makes decisions, but the surrounding system enforces limits. I separate the thinking from the execution. The agent proposes actions; my orchestration layer approves, runs, or blocks them.

Here is the pattern I use.

### 1. Trigger
I start with an event, not a continuous loop. Common triggers are a webhook, a cron schedule, or a new row in a database. I never let an agent poll indefinitely. If there is no new input, the workflow does not start.

### 2. Plan
The agent receives the input and returns a JSON plan. I require three fields: `steps`, `tools`, and `stop_condition`. An example plan looks like this:

```json
{
  "steps": ["fetch_url", "extract_text", "summarize", "send_email"],
  "tools": ["web_scraper", "text_model", "smtp"],
  "stop_condition": "summary_length_under_200_words"
}
```

If the plan is missing any field, the workflow halts. I do not let the agent improvise its own structure.

### 3. Act with hard limits
Each step runs inside a container with a time cap. I set a 60-second timeout per step and a maximum of five steps per run. The agent can request more steps, but the orchestrator denies anything beyond five. I also set a dollar ceiling: if the estimated API cost for the run exceeds $0.50, the workflow pauses for manual approval.

### 4. Observe and reflect
After each step, I capture the raw output and the exit code. If a step fails, the agent gets one chance to revise its approach. I give it the error message and the previous output, then ask for a corrected plan. If it fails a second time, the workflow stops and sends me an alert. I do not allow infinite retry loops.

### 5. Output
The final step writes to a destination I control: a spreadsheet row, an email, or a Slack message. The agent never has direct write access to production databases. It produces a payload, and my system writes it.

### Tools I actually use
- **n8n** for orchestration and visual flow control
- **OpenAI API** (gpt-4o-mini for planning, gpt-4o for complex reasoning)
- **Pinecone** for short-term memory when the workflow needs context from previous runs
- **Apify** for web scraping
- **SendGrid** for email delivery

A typical run costs me between $0.02 and $0.08, depending on how many pages the agent processes. I track every run in a log table with input, output, token count, and cost so I can spot regressions.

### The honest trade-off
The biggest limitation is non-determinism. The same input can produce a different plan on different runs, which makes debugging frustrating. I have seen a workflow succeed five times and fail on the sixth because the model chose a different tool order. I compensate with strict schemas and narrow tool choices, but I never fully eliminate the variability. If you need guaranteed identical output every time, a deterministic script is the better choice.

I review my agent workflows monthly to prune
