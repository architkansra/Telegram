# AI agent workflows

# Building Reliable AI Agent Workflows That Just Work

I first got serious about automating repetitive knowledge work about four years ago. What started as a few scattered scripts grew into a consistent pattern I now use for everything from daily market research to generating briefing documents. What I’ve learned is that the magic isn’t in the model itself—it’s in how you wire everything else around it.

### A minimal, repeatable pattern

Every workflow I build follows the same four stages, in this order:

1. **Trigger** – I start with a scheduler. Whether it’s a cron job, a webhook, or a manual kickoff, the entry point needs to be deterministic. I mostly use n8n for this; its visual node interface lets me set a “Run every Monday at 08:00” trigger in minutes, and I can toggle it on or off without touching code.

2. **Context gathering** – Before the model touches anything, I pull in the data it needs. This could be a list of RSS feeds, a database query, or a file drop. I’ve found that pulling raw text and stripping formatting before passing it to the LLM cuts down on hallucinations and keeps token counts reasonable.

3. **LLM execution** – I pass the gathered context into a prompt template. I keep the prompts lean and structured: a one-sentence goal, bullet-point instructions, and a clear output format (usually JSON or markdown). This makes the output predictable and easier to pipe into the next step.

4. **Post-processing & delivery** – The raw LLM output almost never fits my exact needs straight away. I run it through a small script that validates the structure, extracts the bits I care about, and then pushes the result to where it matters: a Slack channel, a Notion database, an email thread, or a simple HTML file served to my personal site.

### Tools that have stayed useful

I’m not going to list every new framework that pops up. Instead, I’ll name the ones that have proven durable in my setup:

- **n8n** – For orchestration. I like that it’s self-hostable, node-based, and doesn’t lock me into a proprietary format. If I need to swap the LLM provider later, I just swap one node.
- **OpenAI or Anthropic APIs** – For the reasoning layer. I keep a “default model” variable so I can shift between them without rewriting the whole flow.
- **Make (formerly Integromat)** – For lighter jobs. When I just need to move text from A to B with a quick transformation, Make’s visual flow is faster to set up than n8n.
- **Python scripts** – For the post-processing step. A ~30-line script using `pydantic` for data validation and `requests` for delivery has saved me more times than I can count.

### One honest trade-off

The biggest constraint I run into is cost-per-run. Every LLM call costs money, and every additional node in the workflow adds latency. I’ve built flows that cost pennies per execution and others that, if left unmonitored, can quietly add up to a noticeable monthly spend. I keep a simple spreadsheet tracking “runs vs. cost” and set hard limits on how many agents can run per day. If you’re just starting out, I’d recommend picking one trigger and one action, running it for a week, and only then adding complexity.

### What I’d tell my earlier self

Don’t try to automate everything in one go. Start with a single, well-defined task—something that takes you at least an hour a week—and build the workflow around that. Get it running, watch where it breaks, then iterate. The workflow I use today for daily research started as a two-node n8n flow that just fetched three RSS feeds
