# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I used to spend entire Fridays on admin: writing proposals, chasing briefs, formatting invoices, and updating spreadsheets. Now I run most of that through a small fleet of AI agents, and I only intervene at the approval gates. Here is exactly how I set it up, what it costs, and where it still breaks.

## What I mean by an agent

I am not talking about a chatbot that answers questions in a sidebar. I mean an autonomous system that receives a goal, plans a sequence of steps, calls external tools, and delivers an output without me clicking through every turn. For freelancing, that looks like an agent that reads a client brief, researches the client’s public website, drafts a proposal, generates an invoice, and waits for my sign-off before sending anything.

## My stack

I built this on tools that treat APIs as first-class citizens:

- **n8n** for workflow orchestration and webhook handling
- **CrewAI** for defining agent roles and delegating tasks between them
- **OpenAI API** and **Anthropic API** as the underlying models
- **Airtable** as the client database and project tracker
- **Stripe** for invoicing and payment links
- **Slack** for agent-to-human notifications and approvals

The whole thing costs me roughly $120 to $180 per month in API and platform fees, depending on how many proposals I am generating. That is less than what I used to lose in unbilled admin hours.

## The workflow, step by step

Here is the exact path a new inquiry takes through my system.

### Step 1: Intake capture
A potential client fills out a Typeform. The submission hits an n8n webhook, which creates a new record in Airtable with status “New Lead.”

### Step 2: Research agent
One agent in CrewAI is assigned the role of Researcher. It receives the client’s company name and website URL. It scrapes the public homepage, the About page, and any visible pricing page, then summarizes:
- What the company does
- Who the likely decision-maker is
- What services they might need based on their site copy

### Step 3: Proposal agent
A second agent, assigned the role of Writer, takes the research summary and my standard service menu. It drafts a project proposal with:
- A one-paragraph project understanding
- Three scoped deliverables
- A timeline in weeks
- A fixed price based on my rate card

The agent pulls my current rates from an Airtable base so pricing stays consistent without me editing templates.

### Step 4: Invoice agent
Once I mark the proposal as “Approved” in Airtable, a third agent generates a Stripe payment link and a contract draft. It populates the client name, project title, and amount automatically.

### Step 5: Human gate
All outputs land in a private Slack channel. I see the research summary, the proposal draft, and the invoice preview side by side. I click one button to approve or reject. If I approve, n8n sends the email and moves the Airtable record to “Active.” If I reject, the Writer agent gets my feedback and rewrites the proposal.

## Numbers from my practice

Before this setup, I spent about four hours per week on proposal writing, invoicing, and follow-up scheduling. After three months of running the agent workflow, that dropped to roughly forty-five minutes per week, almost all of it spent reviewing Slack notifications.

I also noticed my proposal-to-call conversion rate stayed flat, which told me the agents were not making my pitches worse, but they were making them faster. I now take on one additional small project per month because the admin overhead no longer blocks me.

## The honest
