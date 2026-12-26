# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Workflow

I use AI agents to handle the repetitive parts of my freelance work so I can focus on client strategy.

When I say agents, I mean autonomous workflows that can plan steps, call tools, and correct themselves without me clicking through every prompt. I do not mean a single chat window where I paste text and hope for the best.

Here is how I have structured my freelance practice around them.

## 1. Pick tasks with clear inputs and outputs

I only delegate work to agents when the input is structured and the output is verifiable. Good candidates:

- Researching a prospect’s tech stack before a discovery call
- Turning a recorded client interview into a blog outline and three social posts
- Reconciling line items from a vendor invoice against my contract terms
- Generating boilerplate code for a standard CRUD feature

Bad candidates: open-ended creative direction, high-stakes legal analysis, or anything where a wrong answer costs me a client relationship.

## 2. My stack

I keep the tooling boring so I spend time on client work, not infrastructure.

- **Orchestration:** n8n or Make for visual workflows; LangChain or AutoGen when I need code-level control
- **Models:** API access to a general-purpose model and a smaller, cheaper model for classification tasks
- **Memory:** Supabase or Airtable to store client context and past deliverables
- **Authentication:** OAuth flows so agents can read Google Docs, Slack, or Notion without me handing over passwords

A typical agent costs me between $2 and $12 per project in API tokens, depending on document length.

## 3. A concrete example: prospect research

Before a discovery call, I used to spend forty-five minutes manually scanning a prospect’s website, LinkedIn, and GitHub. Now I run an agent that:

1. Accepts a domain name as input
2. Scrapes the homepage and pricing page
3. Queries public job postings for technology mentions
4. Cross-references the founder’s LinkedIn for recent posts
5. Outputs a one-page brief with talking points and a risk assessment

The agent takes about four minutes. I spend two minutes reviewing it before the call. I bill the research as part of a $350 strategy package, so the agent effectively increases my effective hourly rate without raising the client’s price.

## 4. Pricing with agents

I do not charge by the hour for agent-assisted work. Hourly pricing penalizes efficiency. Instead, I use flat project fees based on the value to the client.

- Content repurposing package: $500
- Lead research and outreach drafts: $400
- Code boilerplate and setup: $750

The client pays for the outcome, not my keystrokes. If an agent cuts my delivery time from eight hours to two, my margin improves while the client’s cost stays the same.

## 5. Client disclosure

I tell clients when I use agents, but I do not lead with it. The conversation goes like this:

> “I use automated research and drafting tools to speed up the preparatory work. You will always review and approve the final deliverable before I submit it.”

This sets expectations without making the client feel like they are buying a robot instead of a freelancer. Some clients ask to see the agent’s raw output; most only care about the finished file.

## 6. The honest limitation

Agents hallucinate. They will invent a feature that does not exist, misattribute a quote, or generate code that references a deprecated library. I never send agent output directly to a client. Every deliverable gets a human review pass, which adds 15 to 30 minutes to the project but prevents costly mistakes. If you are not
