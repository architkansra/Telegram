# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

I started building agent workflows after losing an entire afternoon to manual data entry between five different tools. The system I use now has four parts: a trigger, a planner, a set of tools, and a router that decides when to stop.

Here is how I structure it, what breaks, and where I draw the line.

## What I mean by an agent workflow

A basic prompt chain runs top to bottom. An agent workflow loops. It looks at the output of one step, decides which tool to call next, and can repeat that cycle until a condition is met.

I use this for tasks that have clear inputs, multiple possible paths, and a defined finish line. Examples: triaging incoming support tickets, enriching lead records, or drafting weekly summaries from scattered notes.

## The stack I run

- **Language:** Python
- **Orchestration:** LangGraph (state machines for agents)
- **Models:** Anthropic Claude or OpenAI GPT, depending on which handles the task better; I keep the model choice behind an interface so I can swap it without rewriting the graph
- **Memory:** Chroma vector database for short-term context
- **Actions:** SMTP for email, Slack API for notifications, and a CRM API for record updates

I pin specific model versions in production. Drift breaks workflows more often than bad prompts.

## The anatomy of one workflow

I built a support-ticket workflow that runs like this:

1. **Trigger.** A webhook fires when a new ticket arrives. The payload includes subject, body, customer tier, and timestamp.
2. **Classifier agent.** Reads the ticket and assigns a category: billing, technical, feature request, or spam. It outputs a category and a confidence score.
3. **Router.** If confidence is below 0.8, the ticket goes to a human queue. If it is spam, the workflow ends. Otherwise, it routes to the matching specialist agent.
4. **Research agent.** Queries the vector database for past tickets and documentation. It makes up to three retrieval calls, then stops even if it has not found a perfect match.
5. **Draft agent.** Writes a response using the retrieved context. Temperature set to 0.2. Max output 600 tokens.
6. **Review gate.** For high-tier customers, a human reviews the draft. For standard tier, an automated rules checker scans for forbidden phrases and PII.
7. **Action agent.** Sends the reply via email API and updates the ticket status. If the send fails, it retries up to three times with exponential backoff, then alerts me in Slack.

The whole run takes between 8 and 25 seconds. Most tickets complete in two agent hops.

## Numbers I track

- **Max retries per tool call:** 3
- **Tool call timeout:** 30 seconds
- **Context window per agent turn:** 4000 tokens
- **Tool calls per workflow:** 2 to 5
- **Human review rate:** about 15 percent of tickets

If a workflow exceeds five tool calls, I treat it as a failure and escalate. Long chains increase cost and latency without improving accuracy.

## Where it breaks

The honest limitation is state management. Agents lose context fast. If a workflow spans more than a few steps or waits overnight for a human reply, the agent forgets earlier decisions unless I explicitly write state to a database and reload it at each step. I now treat every agent turn as stateless and pass a structured context object through the graph. That adds boilerplate, but it prevents the kind of silent failures that make agents untrustworthy.

## A checklist before you deploy

- Define the stop condition. An agent without a clear ending will loop until you hit your API
