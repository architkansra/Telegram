# Freelancing with AI agents

# I Freelance Using AI Agents—Here Is My Actual Workflow

The first client project I handed off to an agent was a content audit for a SaaS site. I spent more time fixing the agent’s mistakes than I would have spent doing the audit myself. That taught me the rule I still use: agents handle preparation and drafting, never final delivery.

Here is the system I run now, the tools I use, and where it breaks down.

## What I mean by “agent”

I do not mean a chatbot I babysit all day. I mean a small program that takes a goal, breaks it into steps, calls tools on its own, and reports back when it is done or stuck. I build mine with n8n for orchestration, the OpenAI Assistants API for reasoning, and Notion as the shared memory layer between me and the agent.

## My freelance stack

- **Intake:** Tally form connected to a n8n webhook
- **Memory:** Notion database with one page per client project
- **Reasoning:** OpenAI Assistants API with code interpreter enabled
- **Search:** Serper API for competitor research
- **Delivery:** Email via SendGrid, files via Google Drive

Total monthly tool cost runs around $60–$90 depending on API usage.

## The workflow, step by step

**Step 1: Client intake triggers the project**
When a client submits the intake form, n8n creates a Notion page with the project brief, deadline, and budget. It also creates a folder in Google Drive. The agent gets read access to that Notion page only.

**Step 2: Research agent runs first**
I assign the agent a goal: “Find the client’s top three competitors, list their pricing pages, and summarize their main value propositions.” It uses Serper to search, visits the pages, and writes a one-page brief into Notion. This takes about 10 minutes and costs roughly $0.40 in API tokens.

**Step 3: Drafting agent produces the first version**
For writing work, I give the agent the research brief plus the client’s style guide (a PDF I upload to the assistant’s knowledge base). It drafts the deliverable—usually a blog post, landing page copy, or audit report—and saves it as a Google Doc.

**Step 4: Review agent checks for gaps**
A second assistant reads the draft against the original requirements and flags anything missing: no call to action, wrong word count, missing internal links. It posts a checklist to the Notion page.

**Step 5: I do the human pass**
I open the draft, fix tone issues, verify any facts the agent cited, and delete placeholder text. Then I download the file and send it to the client myself. The agent never sends client-facing messages.

## Numbers I track

| Metric | Before agents | With agents |
|--------|---------------|-------------|
| Research time per project | 3–4 hours | 20 minutes |
| First draft time | 5–6 hours | 45 minutes |
| API cost per project | $0 | $0.50–$2.00 |
| Hours billed per project | 8–10 | 3–4 |

I keep my client rates the same, so the time savings go straight to margin. On a $1,200 project, cutting delivery time from two days to half a day means I can take on more work without hiring a subcontractor.

## How I handle clients

I tell clients I use automation to speed up research and drafting, but I never say an agent wrote their deliverable. If they ask, I say I use internal tools to organize information and produce first drafts, and that I personally review and edit everything before it reaches them
