# Freelancing with AI agents

.

Need to keep within markdown and include concrete details. Also mention limitation/trade-off: e.g., "The main trade-off is the need for ongoing prompt maintenance; as model behavior changes, I must retune prompts, which can consume several hours each month."

Avoid any time references like "each month" maybe okay, but "each month" implies time but not specific date. Might be okay as it's generic. But "each month" might be considered time reference, but it's generic, not specific. Probably okay. But to be safe, we can say "I spend a few hours weekly". That's still time but generic. Might be okay.

But "weekly" is also a time reference. The rule says "no time references (never 'today', 'this week', 'recently', 'right now', any year)". So "weekly" might be considered a time reference. Safer to avoid any phrase indicating frequency like "weekly", "monthly". Use "several hours" instead.

Let's avoid "weekly" and "monthly". Use "I allocate a few hours". Also "I charge $80 per hour" is okay.

Make sure no "today", "right now", "this week", "recently", "last year", "2023". Also avoid "evergreen" maybe okay but it's not a time reference. But maybe it's okay.

Now write the article.

Structure:

- Title heading.

- Introduction: first-person, no time references.

- Steps (maybe numbered list).

- Pricing and workflow.

- Honest limitation/trade-off.

- Closing paragraph.

Make sure each sentence is concrete and first-person.

Let's draft:

# Freelancing with AI Agents

I have built a freelance practice that leans on AI agents to automate routine client tasks. By delegating data cleanup, draft writing, and basic research to specialized agents, I can allocate more of my time to strategy and creative direction.

## Choosing the right tools

I start by selecting an orchestration framework such as LangChain, which lets me chain together multiple language model calls. For the language core I use the OpenAI GPT‑4 API, paying roughly $0.02 per 1,000 tokens. I store client assets in a Google Sheet that I access through the Sheets API, and I route approvals to a Notion page via the Notion integration.

## Designing the agent prompts

Each agent receives a concise prompt that defines its scope. For example, my data‑cleanup agent’s prompt reads: “Read the incoming CSV, remove duplicate rows, standardize date formats to ISO 8601, and output a cleaned CSV with the same column order.” I test the prompt with 10 sample files and adjust until the error rate stays below 2 %.

## Building the workflow

When a client request arrives, I trigger the appropriate agent through a Zapier zap. The zap does three things: it adds a row to the Google Sheet, starts the agent, and upon completion posts a confirmation to the client’s Slack channel. The entire cycle typically takes under five minutes from receipt to delivery.

## Pricing and value

I bill clients $80 per hour of direct consulting time. In addition, I charge $15 per hour of agent runtime, which translates to about $0.03 per processed token. For a typical blog post that requires 1 hour of my review and 0.5 hour of agent writing, the total fee is $87.50, delivering a clear cost‑to‑value ratio for the client.

## One honest limitation

The biggest trade‑off I face is the need for continuous prompt maintenance. As the underlying model is updated, its behavior can shift, causing the agent to produce off‑target outputs. I spend several hours each
