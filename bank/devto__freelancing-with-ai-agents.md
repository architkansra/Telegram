# Freelancing with AI agents

# How I Run My Freelance Business With AI Agents

I am a freelance automation specialist. I help small businesses set up lead capture, content distribution, and internal documentation systems. For the last year, I have not done most of the repetitive work myself. I have a team of AI agents that handle the intake, research, drafting, and delivery while I focus on strategy and final quality control.

Here is the exact setup I use, what it costs, and where it breaks down.

## My stack

I run everything through n8n for workflow orchestration. The language models come from the OpenAI API and Anthropic, depending on which task needs more reasoning versus speed. For multi-step jobs that require one agent to research and another to write, I use CrewAI. Client records live in Notion. Invoices go out through Stripe. I get notifications in Slack so I know when something needs my attention.

My monthly tooling cost is around $60 to $90, mostly API usage. That is the only overhead I have besides my own time.

## The workflow I actually use

### Step 1: Client intake agent
When a new lead fills out my website form, an agent receives the submission. It reads the brief, extracts the budget, timeline, and deliverables, and writes a summary into a Notion database. It also sends the client a follow-up questionnaire with three tailored questions based on what they already told me. Before I built this, I spent about 30 minutes per client copying form answers into a project doc. Now it happens automatically.

### Step 2: Research agent
Once the questionnaire comes back, a second agent pulls public information about the client’s industry: competitor pricing, common customer complaints, and recent blog posts from similar businesses. It condenses everything into a one-page brief. I review this brief in five minutes instead of spending two hours on manual research.

### Step 3: Drafting agent
A third agent writes the first draft of the deliverable—whether that is an automation workflow document, a content plan, or a technical proposal. It pulls from a library of templates I maintain in Notion and matches the tone to the client’s existing website copy. The output is rarely perfect, but it gets me to 70 percent completion in seconds.

### Step 4: Review agent
Before I open the draft, a fourth agent checks it against a style guide I uploaded. It flags passive voice, inconsistent terminology, and missing sections. It also compares the draft against the original client brief to make sure nothing was skipped.

### Step 5: My final pass
I read the draft, make edits, and add the strategic context that an agent cannot invent. For most projects, this takes me 45 to 90 minutes. Without agents, the same project would take me three to five hours from blank page to delivery.

### Step 6: Delivery agent
When I mark a task as complete in Notion, an agent formats the final document, sends it to the client via email, and generates a Stripe invoice. It also logs the project as closed and reminds me to follow up in 30 days if the client has not re-engaged.

## What I charge

I bill project-based rather than hourly. A standard automation setup runs between $1,200 and $2,500. Because the agents handle the repetitive production work, my effective hourly rate is significantly higher than it was when I wrote every document from scratch. I currently manage twelve active clients with this system, and I spend roughly five hours per week on editing and oversight instead of the twenty hours I used to spend on production.

## The honest limitation

Agents are bad at reading between the lines of a client relationship. If a client sends a vague Slack message saying “this feels off,” an agent cannot tell whether they mean the tone, the pricing
