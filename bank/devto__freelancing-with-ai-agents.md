# Freelancing with AI agents

# How I Freelance With AI Agents (Without Losing the Human Touch)

I lost two clients in one quarter because my turnaround was too slow. Both wanted technical docs and small automation scripts, and I was doing every step by hand: intake calls, research, drafting, revision, formatting. I rebuilt my workflow around AI agents, and it changed the economics of my solo practice. Here is the exact setup, the numbers, and the one trade-off I still wrestle with.

## The stack

- **Intake:** Typeform form with 8 questions (scope, audience, deliverable, deadline, budget, examples, constraints, access). A webhook sends the response to a small Python service.
- **Research agent:** A script using the OpenAI Assistants API with function calling. It pulls the client's public docs, competitor pages, and any repo I am given, then returns a structured brief with quotes and source URLs.
- **Draft agent:** A second assistant that takes the brief plus a 2-page style guide I wrote (tone rules, banned phrases, heading conventions) and produces a first draft in Markdown.
- **Delivery agent:** Formats the final Markdown, generates a README, creates a Stripe invoice, and drops everything into a client folder.
- **Human in the loop:** Me. Always me before anything ships.

## The numbers

Before agents, a typical engagement took roughly 18 hours end to end and I could carry 3 active clients. After rebuilding the pipeline, the same engagement takes about 7 hours, and I carry 6 to 7 active clients without extending my working week. My API and tooling cost runs around $45 per month. The gain is not magic; it is that I stopped spending 4 hours per project hunting for citations and reformatting bullet lists.

## The workflow, step by step

**1. Intake and triage (15 minutes)**
The form forces clients to answer specific questions. The agent flags missing information and drafts a clarifying email. I read it, adjust tone, and send. Most clients reply within a day because the questions are concrete.

**2. Research and brief (30 to 45 minutes of agent time, 10 minutes of mine)**
The research agent runs searches against the URLs I provide and returns a JSON brief: key facts, quotable lines with source links, gaps, and a risk list of claims I should not make. I read the brief and delete anything I cannot verify.

**3. Draft (20 to 30 minutes of agent time, 45 to 90 minutes of mine)**
The draft agent writes the first full version using my style guide. My job is not to polish commas; it is to check logic, add the judgment the client is actually paying for, and cut anything that sounds like filler. I have learned that if I let the agent "finish" the piece, the result reads generic. If I treat it as a rough first pass, it saves me hours.

**4. Review loop (30 minutes)**
I run a checklist: every statistic has a source link, every code sample runs, every claim matches the brief, the tone matches the client's audience. The agent cannot do this check reliably, so I do it myself.

**5. Delivery (5 minutes)**
The delivery agent formats files, names them consistently, and creates the invoice. I attach a short note explaining what changed from the brief and what I recommend next.

## Where agents actually help

The biggest win is not writing faster. It is removing the parts of freelancing that drain attention: transcription, citation gathering, formatting, invoice creation, and the first 60 percent of a draft. That leaves me with the work that justifies my rate: scoping, judgment, editing, and client communication.

## The honest limitation

Agents hallucinate. Not often, but enough that a single unverified statistic in a client deliverable can cost more than the time saved. My rule is simple: the agent may propose, but it may never cite. Every number, quote, and technical claim is verified by me against a primary source before delivery. This adds back roughly 20 percent of the time I saved, and it is non-negotiable.

There is also a softer cost. When I lean too hard on agents for drafting, my own writing voice gets rusty. I now block two hours a week for writing with no agent assistance, purely to keep my own judgment sharp.

## If you are starting from zero

Begin with one agent and one bottleneck. For most freelancers, that bottleneck is intake or research, not drafting. Automate the collection and summarization
