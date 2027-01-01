# Freelancing with AI agents

# How I Freelance Using AI Agents

I started using AI agents to freelance because I kept hitting the same wall: I could only bill for hours I was awake. My first agent handled lead qualification. It read intake forms, asked follow-up questions, and booked discovery calls. Now I run a small practice where agents do the repetitive execution and I handle strategy, quality control, and client relationships.

Here is the system I use.

## 1. Pick a narrow, repeatable service

Agents fail when the scope is vague. I only offer agent-powered freelancing for three things:

- Content repurposing (one long article into five social posts, one newsletter, and one LinkedIn thread)
- Lead research (company background, decision-maker names, outreach drafts)
- Support ticket triage (categorizing messages, drafting replies, flagging urgent issues)

Each service follows the same input-to-output pattern, which makes it possible to automate the middle.

## 2. Build the agent stack

I use four layers. You can swap the brands, but the logic stays the same.

**Orchestration:** CrewAI or LangGraph. I define a crew with two agents: one researcher and one writer. The researcher gathers context from a client-provided URL or document. The writer turns that context into a deliverable.

**Memory:** Supabase. I store each client’s brand voice guide, past deliverables, and style preferences as vector records. Before an agent writes anything, it retrieves the three most relevant examples.

**Glue:** Make.com. It watches a Typeform submission, triggers the agent crew, saves the output to Google Drive, and sends a Slack notification to me.

**Payments:** Stripe. I generate a payment link after the client approves the scope. No agent touches money.

## 3. Set human-in-the-loop checkpoints

Agents draft. I approve.

My workflow has three mandatory gates:

1. **Plan gate:** The agent outputs a brief outline. I edit it or reject it before any writing happens.
2. **Draft gate:** The agent produces the first version. I read every line.
3. **Delivery gate:** I paste the final version into the client’s channel myself. The agent never sends email directly.

This adds about 15 minutes of my time per project, but it prevents hallucinated facts and off-brand tone from reaching the client.

## 4. Price by outcome, not by hour

I stopped charging hourly for agent work. Instead, I use flat project fees:

- Content repurposing package: $450 per campaign
- Lead research list (50 prospects): $300
- Support triage setup: $1,200 one-time build plus $200 per month maintenance

Because the agent does the bulk of execution, my effective hourly rate is high. I keep the client price lower than a traditional agency would charge, which makes the offer easy to sell.

## 5. Onboard clients without overwhelming them

Most clients do not need to know how agents work. I sell the result, not the stack.

My onboarding form asks for:

- The goal of the project
- Examples of past work they like
- Who receives the final deliverable
- Any hard constraints (for example, "never mention competitors by name")

I paste those answers into the agent’s memory before the first run. If a client wants changes, they send feedback to me, not to the agent. I update the prompt or the memory and rerun.

## The honest limitation

Agents are probabilistic, not deterministic. The same input can produce a different output on a second run, and agents occasionally invent details when source material is thin. I treat every agent draft as untrusted until I verify it. That verification step is the trade-off: you gain speed, but you cannot fully
