# Freelancing with AI agents

# How I Freelance with AI Agents

I started outsourcing parts of my freelance work to AI agents after a client project nearly burned me out. The deadline was tight, the scope kept growing, and I was doing the same repetitive research and formatting for every deliverable. I built a system where an agent handles the first draft, the data gathering, and the cleanup, while I handle the strategy, the client calls, and the final quality check.

Here is how I run it, what I charge, and where it breaks down.

## What I mean by an AI agent

I do not mean a chatbot that answers questions in a sidebar. I mean a program that can take a goal, break it into steps, use tools to complete those steps, and return a finished artifact without me clicking through every turn.

In my practice, an agent might:
- Read a client brief, pull public data from three websites, and synthesize a competitor summary
- Generate a project structure, write boilerplate code, and run a linter
- Take raw interview notes and turn them into a formatted case study

I still review everything. The agent is a junior associate, not a replacement for my judgment.

## My stack

I keep the toolset small so I do not spend more time maintaining the automation than doing the work.

- **Local LLM runner**: I run models on my machine for sensitive client drafts so nothing leaves my network.
- **Browser automation agent**: I use a headless browser agent to fill out forms, scrape public directories, and compile lead lists.
- **Workflow orchestrator**: I string steps together with n8n so that when a new contract is signed in my CRM, the agent automatically creates a folder, drafts an onboarding email, and adds line items to my invoice template.
- **Code assistant**: I use Cursor for writing and refactoring small scripts that glue the other tools together.

None of these require a enterprise budget. I spend under $60 per month on subscriptions and API usage.

## My workflow, step by step

### 1. Define the boundary
Before I touch an agent, I write down exactly what it is allowed to do and what I must do myself.

Agent does:
- First-pass research
- Formatting and style cleanup
- Boilerplate code generation
- Meeting transcript summarization

I do:
- Client discovery calls
- Pricing and contract negotiation
- Final technical architecture decisions
- Quality assurance and sign-off

### 2. Build a prompt library
I keep a folder of markdown files with prompts for repeatable tasks. One prompt handles "SEO audit first draft." Another handles "turn meeting notes into project proposal." I version them like code. When a client gives feedback, I update the prompt so the next project starts from a better baseline.

### 3. Run the agent in a sandbox
I never let an agent send email or push code directly to a client repository. It outputs to a local folder or a draft in my task manager. I review the output, edit it, and then deliver it myself.

### 4. Track time honestly
I used to bill hourly. Now I bill per project, but I still track how long each step takes.

Example from a recent website copy project:
- Research and competitor audit: agent did it in 18 minutes; I spent 12 minutes verifying links
- First draft: agent generated it in 4 minutes; I spent 40 minutes editing
- Final QA: 25 minutes

Total hands-on time: about 77 minutes. Before I used agents, this same project took me roughly 5 hours. I delivered it in under two hours and charged the same flat fee.

That efficiency is how I fit three extra clients into a month without working weekends.

## The honest trade-off

Agents hallucinate. They invent case studies, misattribute
