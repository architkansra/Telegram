# Freelancing with AI agents

# How I Freelance Using AI Agents

I bill clients for outcomes, not hours. That shift became possible when I stopped treating AI as a writing assistant and started treating it as a junior team member that executes multi-step work without me clicking every button.

Here is how I run a freelance practice where AI agents handle the repetitive execution, and I handle the strategy, quality control, and client relationship.

## What I mean by an agent

To me, an agent is not just a chatbot. It is a system that can take a goal, break it into subtasks, use tools to gather information, and produce a deliverable with minimal hand-holding. The client pays for the final document, dataset, or report. I am paid for designing the system that produces it.

## My stack

I keep the toolset small and replaceable. For orchestration I use CrewAI or AutoGen depending on the project. For connecting apps without writing custom glue code I use n8n or Make. For storage I use Notion or GitHub. For invoicing I use Stripe. I do not build everything from scratch; I wire existing services together and let the agent coordinate them.

## A real workflow I use

One repeatable service I offer is a competitor research brief. A client gives me a list of five companies and a set of questions about their pricing, positioning, and hiring patterns. I used to spend an entire day on manual web research. Now I run an agent workflow that looks like this:

1. The client submits the company list through a simple form.
2. An agent receives the list and searches for each company's website, pricing page, and careers page.
3. A second agent extracts relevant text and structures it into a spreadsheet format.
4. A third agent drafts a short narrative summary comparing the five companies across the client's criteria.
5. I review the draft, fix any hallucinated URLs or outdated pricing, and deliver the PDF.

The agent portion takes about twenty minutes. My review takes fifteen minutes. I charge a flat project fee of $400. If I billed hourly at my usual rate, that same work would take me six to eight hours. The client gets the same brief faster, and I keep the margin difference.

## How I price agent-delivered work

I do not tell clients "I used AI to do this." I tell them what they receive: a research brief, a cleaned dataset, or a set of outreach drafts. I price based on the value of the deliverable, not the time it takes me.

My rule is that if an agent can produce a first draft in under an hour, I charge a flat fee that reflects the market value of the final output. I reserve hourly billing for strategy calls, revisions, and custom system design. This prevents me from being penalized for becoming more efficient.

## Setting up an agent for a client project

When I start a new engagement, I follow these steps:

1. Define the deliverable exactly. If I cannot describe what "done" looks like in one sentence, the agent will not know either.
2. List the tools the agent needs. This might be a web scraper, a Google Sheets writer, or a Slack notifier.
3. Write the agent instructions as if onboarding a contractor. Include tone, formatting rules, and what to do when information is missing.
4. Run the workflow once with dummy data. Check every output manually.
5. Run it once with real data under my supervision. Deliver only after I approve the result.
6. Document the process so I can hand it off or rebuild it if a tool changes.

## The honest limitation

Agents hallucinate. They will invent URLs, misread pricing tables, and confidently state facts that are wrong. I never send agent output to a client without reading it myself. The time I save on execution I spend on
