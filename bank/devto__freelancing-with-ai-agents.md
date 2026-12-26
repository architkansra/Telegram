# Freelancing with AI agents

# How I Freelance With AI Agents

I run a solo freelance practice building internal automation for small marketing and operations teams. My core offer used to be writing standard operating procedures and setting up Zapier chains. Now I sell agent-based workflows: small, autonomous programs that take a client’s raw input, process it through several reasoning steps, and return a finished deliverable.

The shift changed what I can charge and how fast I deliver. Here is how I actually do it.

## The stack I use

I keep the toolset small so I can support it without a dedicated engineer.

- **Orchestration:** CrewAI. I define roles, give each agent a backstory, and wire them together in a sequential process.
- **Reasoning model:** Anthropic Claude via API. I use it for most writing and classification tasks because it follows long-form constraints well.
- **Workflow glue:** n8n self-hosted on a cheap VPS. It catches webhooks from client forms, kicks off the agent crew, and pushes results back to a Google Sheet.
- **Prompt versioning:** A private GitHub repository. Every prompt lives in a `.txt` file with a changelog, so I can roll back when an edit breaks output quality.
- **Billing:** Flat project fees plus a monthly maintenance retainer for monitoring agent logs.

## A real project example

A client needed 200 product descriptions rewritten for SEO. Doing it manually would have taken roughly 20 hours. Instead, I built a three-agent pipeline:

1. **Research agent:** Pulled existing product specs and competitor pages from a CSV, extracted key features, and flagged missing data.
2. **Writer agent:** Turned the research into 150-word descriptions following a strict tone guide and keyword list.
3. **Reviewer agent:** Checked each output against a style sheet, caught keyword stuffing, and returned a pass/fail score.

Total API cost: about $12. Wall-clock time: 90 minutes, most of it spent reviewing failures. I charged the client a flat $2,000. The margin came from not selling hours.

## My standard delivery process

When a new client asks for an agent workflow, I follow the same six steps.

**Step 1: Draw the boundary.** I decide what the agent owns and what a human must touch. Agents handle drafting, enrichment, and formatting. Humans handle final approval, pricing decisions, and anything that touches legal or financial data.

**Step 2: Map the data inputs.** I list every source the agent needs: a Typeform submission, a Notion database, an email inbox, or an exported CSV. If the data is messy, I clean it before giving it to the agent rather than hoping the model will figure it out.

**Step 3: Write system prompts with constraints.** Each agent gets a role, a goal, strict output formatting (usually JSON or Markdown), and a list of things it is not allowed to do. For example: “Do not invent phone numbers. If a contact detail is missing, return the string NOT_FOUND.”

**Step 4: Connect the orchestration layer.** In CrewAI, I set up a sequential process so Agent B only starts after Agent A finishes. I add error handling so a failed API call retries twice before alerting me in Slack.

**Step 5: Run human-in-the-loop review.** The first ten outputs always go through me. I check them against the client’s actual requirements, not just the agent’s self-reported pass/fail score.

**Step 6: Log and iterate.** I save every input and output to a database. After a week of production use, I review the failures and rewrite the prompts that caused them.

## Pricing how I charge

I do not bill by the hour for agent work. Hourly billing punishes
