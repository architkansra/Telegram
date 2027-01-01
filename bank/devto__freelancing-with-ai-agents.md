# Freelancing with AI agents

# How I Freelance Using AI Agents

I started outsourcing parts of my freelance work to AI agents after I spent an entire Saturday reconciling client feedback across three spreadsheets. It was billable work, but it felt like data entry. Now I run a small fleet of agents that handle intake, first drafts, and quality checks before I ever open a document.

Here is how I set it up.

## The stack I actually use

I do not build everything from scratch. My agent stack runs on:

*   **LangGraph** for orchestrating multi-step workflows
*   **Supabase** for storing client briefs, agent memory, and thread history
*   **n8n** for triggering agents when a new form submission hits my website
*   **Anthropic Claude via API** as the model behind most agents
*   **GitHub** for version-controlling prompts and agent configurations

My monthly infrastructure cost stays under $60. The biggest variable is token usage, which I track per client so I can bake it into my pricing.

## The three agents I run

### 1. Intake agent

When a client fills out my project brief, an agent parses the submission and extracts:

*   Deliverables
*   Deadline
*   Tone and style constraints
*   Budget ceiling

It writes a structured project spec and saves it to Supabase. If anything is missing, it sends an automated follow-up email asking for clarification. This step used to take me 30 to 45 minutes per client. Now it takes about two minutes of my review time.

### 2. Drafting agent

Once I approve the spec, a second agent pulls relevant context from my Supabase knowledge base—previous style guides, brand voice examples, and past work—and produces a first draft. I give it strict boundaries: output length, format, and which claims require citations.

For a standard 1,200-word article, the drafting agent costs roughly $0.12 to $0.18 in tokens and produces a draft in under three minutes. I still write the final version myself, but starting from a structured draft cuts my production time by about 40 percent.

### 3. QA agent

Before I send anything to a client, a third agent checks the draft against the original spec. It flags:

*   Missing sections
*   Inconsistent terminology
*   Unverified claims
*   Tone mismatches

It returns a checklist with line references. I fix what it catches, then do one final human pass.

## How I price it

I bill clients per project, not per hour, so efficiency goes straight to my effective rate. Before using agents, I charged $90 per hour and often worked 20 hours on a project that now takes me 12. My effective rate moved from roughly $90 per hour to about $150 per hour because the agent handles the repetitive layers.

I do not charge clients extra for agent usage. I treat it as my overhead, the same way I treat my laptop or software subscriptions. If a client asks, I explain that agents handle the first draft and I handle the strategy, editing, and accountability.

## My honest limitation

Agents are mediocre at novelty. They excel at patterns I have seen before, but they struggle when a client wants a genuinely new voice, a controversial take, or work in a regulated industry where a single wrong sentence creates liability. I spend about 25 percent of my project time correcting or rewriting agent output. If I tried to remove myself from the process entirely, quality would drop and clients would notice.

## What I would do differently if I started over

I would begin with one agent, not three. My first attempt was a monolithic agent that tried to intake, draft, and review in one pass. It
