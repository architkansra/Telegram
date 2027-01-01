# Freelancing with AI agents

# Freelancing With AI Agents: My Workflow

I use AI agents to draft proposals, summarize client briefs, and generate first versions of code or copy. An agent, in my setup, is not just a chat window. It is a scripted sequence that takes an input, runs it through one or more language models, checks the output against rules, and either delivers it or hands it off to another step. I have built these sequences with n8n and LangChain, and I run smaller agents directly through a local Llama model when I need to keep client data off external servers.

Here is how I fit them into freelance work without breaking client trust or my own quality bar.

## Where agents actually save time

I do not let agents talk to clients directly. Every client-facing message passes through me first. What I delegate to agents is the invisible labor:

- **Proposal drafting.** When a client sends a brief, I paste it into an agent that extracts deliverables, deadlines, and budget signals. It returns a structured outline I turn into a proposal in about ten minutes instead of forty.
- **Code scaffolding.** For web projects, an agent reads my notes and spits out a starter repository with folder structure, configuration files, and placeholder components. I review, refactor, and build on top of it.
- **Copy remixing.** A client blog post becomes three social captions and a newsletter blurb through an agent that follows a tone guide I wrote once and update quarterly.

On a typical project, agents handle roughly 30 to 40 percent of the production work. I still do the architecture, the final edit, and the client relationship.

## My step-by-step process

**1. Capture the brief.** I ask clients to fill out a short form with five questions: goal, audience, format, deadline, and examples they like. If they send an email instead, I paste it into an agent that reformats it into those five fields.

**2. Scope with an agent.** I run the structured brief through a scoping agent that suggests deliverables, flags missing information, and estimates hours. I adjust the estimate based on my own experience, then send the client a fixed-price quote.

**3. Build the agent for the job.** If the project is repeatable—say, monthly newsletter production—I build a dedicated agent. It pulls the previous issue, reads my style notes, drafts the next issue, and saves it as a draft in my writing app. I spend one to two hours building it once, then five minutes reviewing each month.

**4. Produce the first draft.** For one-off work, I run a single agent pass to get a rough version. I never submit that version directly. I rewrite at least half of it, check facts, and run it through a grammar checker.

**5. Deliver and document.** I send the final work with a short note explaining what I did and where I used automation. Most clients do not ask for details, but having the note ready prevents misunderstandings later.

## Tools I use

- **n8n:** for visual workflows that connect forms, language models, and file storage.
- **LangChain:** for chaining model calls with logic and memory.
- **Obsidian:** for storing prompts, client style guides, and agent configurations as markdown files.
- **Local Llama via Ollama:** for jobs where I cannot send client text to a cloud API.

I pay roughly $20 to $60 per month in API and hosting costs depending on volume. That is cheaper than hiring a subcontractor for the same repetitive tasks.

## Pricing with agents in the mix

I charge by the project, not by the hour. If an agent cuts my production time from eight hours to three, I still price based on the value to the client, not my internal clock. I have found
