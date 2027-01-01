# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work Without Replacing Myself

I used to spend six hours every week copying data from client spreadsheets into email templates, then proofreading the same three paragraphs over and over. The work was billable, but it was not satisfying. Now I build small AI agents that handle the first draft, and I spend my time on the parts clients actually pay for: strategy, quality control, and relationship management.

Here is how I do it, what I charge, and where the system breaks down.

## What I mean by an AI agent

An assistant answers a question. An agent takes a job from start to finish with minimal hand-holding. In my freelance work, an agent is a scripted workflow that:

1. Receives an input (a URL, a CSV, a form submission).
2. Retrieves or processes information using an LLM.
3. Formats the output (email draft, spreadsheet row, Slack message).
4. Pauses for my approval before anything reaches the client.

I do not let agents talk to clients directly. They prepare the work. I ship it.

## My stack

I keep the stack boring so I do not spend my billable hours debugging infrastructure:

- **n8n** for workflow orchestration (self-hosted on a $10/month VPS)
- **LangChain** and **CrewAI** for multi-step reasoning when one prompt is not enough
- **OpenAI API** (GPT-4o) for most generation tasks
- **Anthropic Claude** for long-document analysis where context length matters
- **Supabase** for storing client job records and output history
- **Gmail API** and **Slack API** for sending drafts and notifications

Monthly infrastructure cost runs about $35–$50 depending on API usage.

## A concrete example: content repackaging

One recurring client pays me to turn their long-form articles into social media distribution. Before automation, I read the article, wrote three LinkedIn posts, one Twitter thread, and a newsletter summary. It took about four hours per article.

Now the agent does this:

1. Client drops the article URL into a Typeform.
2. n8n fetches the page HTML and extracts the main text.
3. A CrewAI crew with three roles—researcher, writer, and editor—processes the text:
   - Researcher pulls out key statistics and quotes.
   - Writer drafts the LinkedIn posts, Twitter thread, and newsletter blurb.
   - Editor checks tone against a style guide I uploaded as a PDF.
4. All four drafts land in a Slack channel for my review.
5. I tweak what needs tweaking and hit send.

The agent takes about three minutes. My review takes fifteen. I still bill the client $250 per article because they are buying the result, not my hours. My effective hourly rate went from roughly $60 to over $800.

## How I price agent-based work

I do not charge by the hour for automated deliverables. I charge by outcome. My current pricing bands:

- Simple one-step agent (fetch data, format email): $150–$300 per setup
- Multi-agent workflow with approval gates: $400–$900 per setup
- Ongoing maintenance and monitoring: $100–$250 per month per client

The client pays once for the build, then a small retainer if I keep the agent running. Because the marginal cost of running the agent is usually under $1 in API tokens per job, the margin is high.

## The honest limitation

Agents hallucinate. They misread tables, invent statistics, and occasionally address the wrong client name in a mail merge. I never let
