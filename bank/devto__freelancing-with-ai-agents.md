# Freelancing with AI agents

# Freelancing with AI Agents: What Actually Works for Me

I freelance as a developer and technical writer, and AI agents are now a normal part of my toolkit. Not a replacement for judgment, and not a magic income multiplier. Just a set of tools that shave hours off repetitive work when I use them with clear boundaries.

## What I Mean by "Agent"

For me, an agent is a language model that can call tools in a loop: search the web, read files, run code, query a database. The loop matters. A plain chatbot answers once. An agent can try, check, and retry. That difference is what makes it useful for freelance work beyond simple text generation.

## Three Tasks I Delegate

### 1. Prospect research

I keep a Notion table of leads. For each company I want to pitch, I used to spend about twenty minutes clicking through their site, docs, and job posts. Now I run an agent with a prompt like:

> Read these three URLs. Return JSON with: company_summary, likely_tech_stack, one_concrete_pain_point, one_idea_for_how_I_can_help, confidence_score.

I review the JSON before any outreach. The agent cuts research to roughly two minutes per lead, and the structured output keeps me from skimming past useful details.

### 2. First drafts, never finals

For a blog post, I hand the agent a brief: audience, goal, three must-cover points, and a tone note. It returns an outline with headings and bullet evidence. I write the prose myself. The outline saves me about thirty minutes of staring at a blank page.

For code, I use an agent to scaffold tests and boilerplate. I still read every line before committing. The agent is faster at typing the boring parts; I am still responsible for correctness.

### 3. QA and cleanup

Before I deliver a project, I run an agent over the repo with a checklist: lint errors, missing env examples, obvious security smells, unused dependencies. It is not a substitute for a real review, but it catches the small stuff I forget when tired.

## The Tools I Actually Use

I keep the stack boring on purpose:

- **Claude** for reasoning-heavy tasks like outlining and code review prompts.
- **Cursor** for in-editor code changes and quick refactors.
- **n8n** for automating the glue between tools, like turning a lead URL into a Notion row with the agent's JSON attached.

I do not chase every new framework. Switching tools costs me more than any marginal gain.

## What I Charge For

Clients pay for outcomes, not for how I produced them. I do not advertise "AI-powered" in proposals. I advertise faster turnaround and thoroughness, then deliver. A typical technical blog post that used to take me six hours now takes about three, and I reinvest that time into better research and editing. My rate did not drop; my margin improved.

## The Honest Limitation

Agents hallucinate. Confidently. I once received a beautifully written summary of a company's product that was half wrong because the agent invented features from marketing language. That is the trade-off: speed versus verification. My rule is simple. Nothing leaves my desk for a client without a human pass. If I cannot verify a claim in five minutes, the agent's output goes in the trash, not the deliverable.

There is also a privacy line. I never paste client code, internal docs, or credentials into a hosted agent. For sensitive work, I use local models or redact aggressively. Convenience is not worth a breach.

## If You Want to Start

Pick one repetitive task that eats at least thirty minutes a week. Write a prompt with a strict output format. Run it ten times. Keep a note of every mistake it makes. Adjust the prompt until the mistake rate is tolerable, then add a human review step. That is the whole system. The agents get better, but only if your instructions get better first.
