# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner's Guide

I built my first AI agent workflow to qualify inbound sales leads. It replaced a manual process that took my team about twenty minutes per lead. The agent now handles the research, scoring, and CRM update in under a minute, and it only escalates to a human when its confidence score falls below 0.85.

Here is how I think about agent workflows, the stack I use, and the trade-off you should accept before deploying one.

## What an agent workflow actually is

A standard LLM prompt is stateless: you send input, you get output. An agent workflow adds a loop. The model can call tools, observe the results, decide whether it has enough information, and either call another tool or produce a final answer.

I treat an agent workflow as a directed graph with four recurring nodes:

1. **Planner** – The LLM decides what to do next based on the goal and current state.
2. **Tool executor** – The system runs an API call, database query, or web search.
3. **Observer** – A separate step (or the same LLM with a different prompt) evaluates the tool output.
4. **Router** – Based on the observation, the workflow either loops back to the planner, proceeds to the final answer, or hands off to a human.

Without this loop, you just have a fancy completion. With it, you have a system that can recover from missing information and multi-step ambiguity.

## A concrete workflow I run in production

The lead qualification agent follows this exact sequence every time a new form submission hits our webhook:

**Step 1: Parse and enrich**
The workflow receives the lead's name, email, and company. It passes the company domain to a search tool (I use Serper.dev) and a scraping tool (Apify) to pull the company's "About" page and recent blog headlines.

**Step 2: Score the lead**
An LLM receives the raw enrichment data and the ideal customer profile. It outputs a JSON object with three fields: `fit_score` (0–100), `reasoning` (one sentence), and `recommended_action` (nurture, sales_outreach, or discard).

**Step 3: Confidence gate**
If `fit_score` is above 80 and `recommended_action` is sales_outreach, the agent drafts a personalized email using the scraped blog headline as an icebreaker. If the score is between 40 and 80, it writes a Slack message to the sales channel asking for a quick review. If below 40, it logs the lead as low-priority in the CRM and stops.

**Step 4: Write back**
The agent updates a PostgreSQL record with the score and reasoning. If an email was drafted, it creates a draft in Gmail via the Gmail API but does not send it. A human must click send.

The whole run costs roughly $0.12 in API tokens and takes about 45 seconds. Manually, the same research took a sales rep 18 to 22 minutes.

## The stack I use

I keep the stack boring so debugging stays manageable:

- **Orchestration:** LangGraph (Python). It lets me define the workflow as a state machine with explicit edges, which makes it easy to see where an agent got stuck.
- **LLM:** OpenAI GPT-4 for planning and reasoning; GPT-3.5 for simple formatting tasks where cost matters more than nuance.
- **Memory:** Redis for short-term conversation state within a single run; PostgreSQL for long-term lead records.
- **Tools:** Serper.dev for search, Apify for website scraping, Gmail API for drafts, Slack webhook
