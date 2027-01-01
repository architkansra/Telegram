# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Doing Every Step Myself

I started using AI agents to handle the repetitive parts of freelance projects. Not to replace my judgment, but to handle the parts that used to eat my afternoons.

When I say "agent," I mean an LLM connected to tools, given a goal, and allowed to loop through steps until the task is done. It can search the web, read a file, call an API, write a draft, check its own output, and try again if something is missing. I do not let agents talk to clients or send invoices. I use them for production work inside projects I already own.

## The stack I actually use

I run most of my agent workflows in Python with LangChain and CrewAI, orchestrated through n8n. For the model layer, I alternate between the Anthropic API and OpenAI's API depending on whether I need stronger reasoning or faster drafting. I store client brand guides and past work in a vector database so the agents can reference tone and style without me re-uploading context every time.

My monthly API spend runs between $80 and $150, depending on how many large batches I process. That is a line item I bill into my project estimates.

## A concrete client example

A client hired me to rewrite 60 product descriptions for an e-commerce site. In the past, this would have taken me two full days: reading the old copy, researching competitor keywords, drafting, and checking keyword density.

I built a three-agent workflow instead:

1. **Research agent**: Reads the existing product data, pulls the top three competitor pages for each category, and extracts the keywords they rank for.
2. **Writing agent**: Drafts each description using a brand voice document I uploaded once at the start of the engagement.
3. **Review agent**: Checks each draft against a style guide I provided, flags missing keywords, and rewrites sentences that sound generic.

The agents produced a first draft for all 60 products in about twenty minutes. I reviewed and edited them in forty-five minutes. Total active time: just over an hour.

I project-priced this at $750. If I had billed hourly at my usual $80 rate, I would have earned roughly $160 for two days of work. Using agents, I earned $750 for about five hours of total involvement across setup, review, and delivery.

## Another workflow I repeat

Lead enrichment is another task I hand to agents. A client gives me a CSV with 200 company domains. An agent visits each site, identifies the likely decision-maker role, finds the email format used by that company, and writes a personalized first line based on the company's About page.

The agent outputs a cleaned spreadsheet. I spend two hours spot-checking random rows and fixing obvious errors. Without the agent, that same list would take me a full week of manual searching.

## How I price agent-assisted work

I do not charge clients for "using AI." I charge for the outcome. If I can deliver a project in five hours that used to take two days, I still price based on the value to the client, not my clock time. I build a buffer into my estimates for agent setup, prompt tuning, and the review pass I always do before delivery.

My general rule: if a task happens more than once a month across different clients, it is a candidate for an agent workflow. If it happens once and never again, I do it manually.

## The honest limitation

Agents hallucinate. They will confidently invent a competitor's pricing, misread a brand guideline, or skip a step in a multi-part instruction without telling you. I treat every agent output as a first draft that requires human review. If I am not willing to spend time checking the work, I
