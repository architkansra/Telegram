# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I spent three months debugging an agent that kept rewriting its own instructions mid-task. It would start by researching a topic, then decide halfway through that it needed to change the research question, discard its progress, and start over. The fix wasn't a smarter model. It was a stricter workflow.

An AI agent workflow is not a chatbot. It is a loop where a language model selects a tool, executes it, observes the result, and decides whether to act again or stop. Without boundaries, that loop becomes expensive, unpredictable, and impossible to audit.

Here is how I structure agent workflows so they run the same way every time, regardless of who reads this or when they deploy it.

## The four components I always include

Every agent workflow I build runs on four layers. If one is missing, the system drifts.

**1. Goal decomposition**
The agent receives a high-level objective and breaks it into ordered subtasks. I do not let the model improvise the order. I define a fixed sequence or a small set of allowed transitions. For example, a research agent must search before it summarizes, and it must summarize before it saves.

**2. Tool registry**
I explicitly list every tool the agent may call. Each tool has a strict input schema and a single responsibility. Examples:
- Web search (returns five URLs and snippets)
- Page scraper (returns cleaned text, max 4,000 characters)
- Calculator (accepts one expression, returns one number)
- Database reader (read-only SQL, parameterized only)
- Email sender (requires recipient, subject, body, and a confirmation flag)

The model cannot invent new tools. It can only choose from this registry.

**3. Memory**
Short-term memory holds the current conversation and tool outputs. Long-term memory stores facts the agent needs across runs. I use a vector database for long-term recall, but I only allow the agent to write to it after a human review step. Unrestricted write access to memory is how agents start hallucinating context from old runs.

**4. Execution controller**
This is the most important layer. It enforces:
- Maximum iterations (I set this to 5 or 10, never unlimited)
- Timeout per tool call (30 seconds)
- Budget cap (maximum token spend per run)
- Human approval gate for any action that sends data outside the system

## A concrete workflow: competitive price monitoring

This is a workflow I have run in production. The goal: collect competitor pricing for a product category and flag changes greater than 10 percent.

**Step 1: Parse input**
The agent receives a list of URLs and a target CSS selector for price elements. It validates that each URL is on an allowed domain list.

**Step 2: Scrape**
For each URL, it calls the scraper tool. If a page requires JavaScript, it routes to a headless browser tool instead. It records HTML status codes and skips any page that returns 403 or 500.

**Step 3: Extract**
An extraction prompt runs on the scraped text with temperature set to 0.2. It looks for currency, numeric value, and date. If extraction fails twice, the agent marks that URL as "manual review" and moves on.

**Step 4: Compare**
The agent loads the previous price from a database table. It calculates the percentage difference. If the difference exceeds 10 percent, it drafts a Slack message.

**Step 5: Approve and send**
The agent does not send the message itself. It writes the draft to a review queue. A human clicks approve, and only then does the email or Slack tool fire.

**Step 6: Log**
The agent writes the result—URL, old price, new price, timestamp
