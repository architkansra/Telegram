# AI agent workflows

# AI Agent Workflows: A Practical Build Log

I once let an agent run unattended overnight and woke up to a $19 API bill and a Slack channel full of duplicate summaries. The agent had decided that "summarize these three pages" meant it needed to browse, rewrite, re-browse, and rewrite again until I manually killed the process. That mistake taught me what most agent tutorials leave out: a workflow is not just an LLM with a tool list. It is a bounded loop with explicit exit conditions, cost caps, and state management.

Here is how I build agent workflows that run without babysitting.

## What I mean by an agent workflow

To me, an agent workflow is a deterministic shell around a non-deterministic model. The shell handles scheduling, tool permissions, memory, and error recovery. The model handles reasoning and tool selection. If you remove the shell, you have a chatbot. If you remove the model, you have a cron job. The value is in the combination.

A minimal workflow needs four parts:

1. **An orchestrator** – decides which step runs next.
2. **Tools** – functions the model can call (web search, database read, email send).
3. **Memory** – a place to store previous outputs so the agent does not repeat work.
4. **A hard stop** – a maximum number of iterations or a dollar limit after which the workflow halts.

## A concrete example: competitor price monitor

I built a workflow that monitors competitor pricing pages and alerts me when something changes. It runs on a schedule, but I will describe it as a single execution so the logic is clear.

**Stack I used:**
- Python with LangGraph for orchestration
- OpenAI API for reasoning
- Serper API for web search
- Airtable for storing previous snapshots
- Slack webhook for notifications

**The workflow steps:**

1. **Ingest input.** Read a list of URLs from an Airtable view. I limit this to ten URLs per run to keep token usage predictable.
2. **Fetch and extract.** For each URL, the agent calls a fetch tool, then an extraction tool that pulls out pricing tables and product names. I cap the extraction at 2,000 tokens per page.
3. **Compare against history.** The agent looks up the previous snapshot for that URL in Airtable. If the price changed by more than 5 percent, it flags the item.
4. **Draft a message.** It writes a short Slack message: product, old price, new price, URL.
5. **Publish conditionally.** It only posts to Slack if at least one flagged item exists. Otherwise it writes "No changes" to a log and ends.

**Numbers that keep it safe:**
- Maximum 5 reasoning loops per URL. If the agent cannot extract a price after five tries, it marks the URL as failed and moves on.
- 30-second timeout per tool call. Slow websites do not block the whole run.
- $0.50 hard ceiling per execution. I check the accumulated cost before the Slack step and abort if the limit is reached.

## The honest limitation

Agents are non-deterministic. Give the same input twice, and the model may choose different tools or phrase the output differently. That makes regression testing difficult. I cannot guarantee that a workflow that worked last month will produce identical results next month, even if nothing in my code changed. The trade-off is autonomy versus predictability: the more freedom I give the agent to choose tools and order steps, the harder it is to audit and repeat.

## How I start a new workflow

I never begin by prompting an LLM. I begin by drawing the workflow on paper as a flowchart with boxes and arrows. Each box is either a human decision, a tool call, or a model call.
