# AI agents

# What I Actually Run My AI Agent On

I spent three months over-engineering an agent before I cut it down to something that actually works.

The version I use now is boring on purpose. It's a single Python process, roughly 400 lines, running on a $6/month VPS with 1GB RAM. No Kubernetes. No vector database. No framework heavier than the OpenAI client library and a SQLite file.

Here's the loop:

1. A cron job fires every 15 minutes and pulls new items from an RSS feed into a `queue` table.
2. The agent reads the next 5 rows, sends them as one batched prompt with a strict JSON output schema (tool calls disabled, function calling forced to `{"summary": str, "action": enum}`).
3. A validator checks the JSON parses, the action is in the allowed enum, and the summary is under 280 characters. Failures get retried twice, then logged to `dead_letter`.
4. Approved actions write to an `outbox` table. A separate worker drains the outbox and posts.

The thing that made the biggest difference wasn't a smarter model. It was forcing structured output. Before I did that, maybe one in eight runs would hallucinate a field name or nest the action inside the summary. After I pinned the schema and added the validator, failure rate dropped to under 2%.

The honest trade-off: this setup is slow. A batch takes 8–12 seconds to process, and I lose real-time feel entirely. If I needed sub-second responses I'd need a streaming loop and probably a different queue. For my use case — digesting and routing content — 15-minute latency is fine, and the simplicity is worth more than speed.

One rule I follow: the agent never touches external APIs directly. Everything goes through the outbox. If the agent could post, it would eventually post something wrong. Keeping writes behind a dumb drain worker means I can kill the agent mid-run without leaving half-published state.

If you're building your first agent, start with the outbox pattern. It's the single decision I wish I'd made on day one.
