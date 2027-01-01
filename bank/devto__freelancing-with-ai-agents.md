# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What Actually Bills

I bill clients for outcomes, not hours, but I still track where my time goes. A client brief that used to take me two days now takes me six hours. The difference is an agent I built to scrape public filings, summarize competitors, and draft a project outline.

Here is how I use AI agents in freelance work, what I charge for, and where the system still breaks down.

## What I mean by an agent

I do not mean a chatbot that answers questions in a sidebar. I mean an autonomous loop: the agent plans a task, acts on it through tools, observes the result, and repeats until the goal is met or it hits a limit.

For freelance work, I run agents for three repeatable jobs:

- **Research briefs:** Search the web, pull pricing pages, read PDFs, and output a structured brief.
- **First-draft code:** Scaffold a repository, write boilerplate, and run lint checks before I review it.
- **Admin intake:** Parse client emails, extract requirements, and create tasks in my project board.

I do not let agents talk to clients directly. They draft, I send.

## My current stack

I keep the stack small so I am not maintaining infrastructure instead of billing.

- **CrewAI** for orchestrating multiple agents with different roles (researcher, writer, reviewer).
- **Ollama** running Llama 3 locally for drafts that contain client data I do not want sending to a public API.
- **Serper.dev** for Google search results inside agent workflows.
- **Make** to connect agent outputs to Notion and Slack without writing glue code.
- **GitHub** for version control on anything the agent writes.

A typical research agent costs me under $2 in API tokens per brief. If I bill that brief at $150, the margin is obvious.

## A concrete workflow

Last month I took on a website migration project. Instead of manually auditing the old site, I did this:

1. I gave the agent a sitemap URL and a list of priority pages.
2. The agent crawled the pages, extracted headings and metadata, and flagged missing alt text.
3. It compared the structure against a competitor’s site and produced a content gap report in Markdown.
4. I reviewed the report, edited three sections, and delivered it to the client.

Total agent time: about twenty minutes. My review time: forty-five minutes. I billed a flat project fee, so the efficiency went straight to margin.

## Pricing and disclosure

I charge per project, not per hour. If an agent cuts my delivery time from two days to four hours, the client still pays for the outcome, not my clock time. That is the point of freelancing.

I disclose agent use in one sentence in my contract: "I may use automated tools to assist with research and drafting; all final deliverables are reviewed by me." I have never had a client object, but I have had clients ask me not to put their raw data into a public model. For those clients, I run everything through Ollama locally.

## The honest limitation

Agents are confident when they are wrong. One of my research agents once invented a competitor’s pricing tier because it misread a PDF table. I caught it during review, but if I had shipped it blind, it would have damaged my credibility. I now treat every agent output as a first draft that requires human verification. If you cannot review the work, you cannot use the agent.

## What I would do if I were starting now

I would pick one repetitive task I hate—intake forms, competitor research, or boilerplate code—and build a single-agent workflow for it. I would not try to automate my entire business at once. Once that agent saves
