# Freelancing with AI agents

# How I Freelance Using AI Agents

I bill $120 an hour for automation work, but I do not type every line myself. Over the past two years, I shifted from doing all the execution to managing a small team of AI agents that handle research, drafting, and basic coding while I focus on client strategy and quality control.

Here is the exact system I use.

## What I mean by an agent

An agent is not just a chat window where I paste prompts. It is a script that takes an input, decides which tools to use, calls an API or a database, checks its own output against a rule set, and returns a finished artifact. I run mine on a local machine with Python and connect them to client data through API keys. They do not replace me; they handle the repetitive middle of a project so I can bill for the edges.

## My freelance stack

I keep the toolset boring so it does not break when something updates.

- **Language:** Python
- **Reasoning:** An LLM API with structured output enabled
- **Memory:** A local vector database that stores client briefs, style guides, and past project specs
- **Orchestration:** A simple task runner that chains agents together in sequence

The total monthly cost for API usage and hosting runs between $40 and $80, depending on how many projects are active.

## The workflow I use for every client

### Step 1: Intake agent
When a client sends a brief, I paste it into an intake agent. The agent extracts deliverables, deadlines, technical constraints, and success metrics. It outputs a one-page project specification that I review before sending a contract.

This used to take me two hours of back-and-forth email. Now it takes fifteen minutes.

### Step 2: Research agent
For content or technical projects, I spin up a research agent. It reads the project specification, pulls relevant context from my vector database, and summarizes industry standards or competitor approaches. I give it a list of approved sources so it does not wander into irrelevant territory.

I save roughly four hours per project here.

### Step 3: Drafting agent
The drafting agent produces the first version. If it is a website, it writes HTML and CSS. If it is a blog post, it writes the full draft. If it is a data cleanup script, it writes the Python code. It references the client’s style guide stored in the vector database so the tone matches their previous work.

I never send this draft to the client untouched.

### Step 4: Review agent
A second agent checks the draft against the original specification. It flags missing sections, wrong formatting, or contradictions. It returns a list of issues, which I fix manually or send back to the drafting agent for revision.

### Step 5: Human delivery
I review everything myself, add the client-specific nuance the agents miss, and send the final work through my normal channels. The client interacts only with me.

## The numbers

Before I used agents, I completed about four client projects per month. Now I handle ten to twelve without working more hours. My effective rate has gone up because I charge flat project fees based on value, not hourly rates based on keystrokes. The agents do not appear on the invoice; the client pays for the outcome.

## The honest limitation

Agents are excellent at execution but weak at judgment. They will confidently write code that works technically but ignores the client’s unspoken business context, or draft an email that sounds right but misses the tone of a tense negotiation. I still have to read every output and make the final call. If you treat an agent as an autopilot, you will send bad work to clients and lose them.

## What I would do if I started over

I would pick one repeatable service—such as SEO audits, landing page copy
