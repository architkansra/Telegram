# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I started outsourcing parts of my freelance work to AI agents. Not chatbots that answer questions, but autonomous loops that take a goal, break it into steps, and execute them with minimal hand-holding. The result is not that I work less. It is that I can take on more clients without dropping quality on the ones I already have.

## The stack I actually use

I run a small stack that costs under two hundred dollars a month in API fees and software subscriptions. My core pieces are:

- An LLM provider with a large context window (I use Anthropic, but OpenAI works the same way)
- A vector database for client context (I use pgvector inside Postgres, but Pinecone is a common alternative)
- An orchestration framework (I use LangChain; CrewAI is another solid option)
- An automation layer for webhooks and scheduled jobs (I use n8n self-hosted; Make works if you prefer cloud)

Everything talks through APIs. I do not paste client briefs into a public web chat.

## A typical client project, step by step

Here is how one project moves through my system.

### 1. Intake
When a client submits my contact form, a webhook fires to my automation layer. An agent reads the brief, extracts the budget, timeline, and technical requirements, and compares them against my standard services sheet. If information is missing, the agent drafts a follow-up email asking exactly what it needs. If everything is present, it drafts a proposal based on a template I maintain.

I still write the final proposal myself, but the first draft is already 80 percent complete. I went from spending four hours on a proposal to forty-five minutes.

### 2. Research
Once a project starts, I give the agent access to the client’s public site, their competitor sites, and any brand guidelines they shared. The agent crawls those pages, summarizes the client’s voice, their product positioning, and their main technical stack, then drops a research brief into my project folder.

This used to take me an afternoon of manual browsing. Now it takes ten minutes of reading the agent’s output.

### 3. Execution
Depending on the project, the agent does different things:

- For writing projects, it drafts articles or documentation based on my style guide and the research brief.
- For coding projects, it scaffolds a repository, writes boilerplate, and generates unit tests based on the requirements document.
- For data projects, it cleans CSV exports and maps fields between two APIs.

I never let an agent ship directly to a client. I review every line, run the tests, and make editorial changes.

### 4. Delivery and admin
When the work is done, another agent drafts the invoice, attaches the deliverables, and sends it through Stripe. It also logs the project details into my time-tracking spreadsheet so I have a record for taxes.

## The numbers

Across the last several projects I tracked, here is what changed:

- Proposal time: down from four hours to forty-five minutes
- Initial research: down from three hours to twenty minutes
- First-draft code or content: produced by the agent in minutes instead of hours
- Monthly tool spend: roughly one hundred eighty dollars in API and hosting costs
- Effective hourly rate: up by about forty percent because I bill for outcomes, not for hours spent researching

## The honest trade-off

Agents hallucinate. They will confidently cite an API endpoint that does not exist, invent a client feature, or write code that looks correct but fails in production. I treat every agent output as a junior contractor’s first draft: useful, but not trustworthy without review. The time I save comes with a requirement that I stay deeply involved in quality control. If you are not willing
