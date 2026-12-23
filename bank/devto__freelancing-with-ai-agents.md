# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I started experimenting with AI agents six months ago because I was drowning in repetitive tasks. Not the fun kind of drowning—the kind where you're billing 30 hours a week but only 18 of those are actually billable work. The rest was proposal writing, scope clarification emails, status updates, invoice formatting, and the endless back-and-forth that eats margins.

Now roughly 40% of my weekly hours are handled by agents I've built and refined. My income didn't drop. My client satisfaction scores actually improved. Here's the system.

## What I Mean by "Agent" (And What I Don't)

I'm not talking about ChatGPT with a fancy prompt. I mean autonomous loops that take a goal, break it into steps, execute those steps using tools, evaluate results, and iterate—without me babysitting each turn.

My stack: **LangGraph** for orchestration, **Claude 3.5 Sonnet** as the reasoning engine, **Firecrawl** for web research, **Google Sheets API** for structured data, **Gmail API** for email actions, and **Notion API** for project tracking. All hosted on a $20/month Railway instance.

Total build time: about 40 hours spread across three weekends. Maintenance: maybe 2 hours a month.

## Agent 1: Proposal Drafting (Saves 5–7 Hours/Week)

**Input:** A forwarded RFP email or a pasted client brief.  
**Output:** A complete proposal document in my Notion proposals database, ready for my 15-minute review.

The agent:
1. Extracts requirements, budget signals, timeline, and decision-maker info from the source text
2. Searches my past proposals (stored in Notion) for similar projects and pulls winning language
3. Checks the client's website and LinkedIn for company size, tech stack, recent news
4. Drafts the proposal using my template: executive summary, approach, timeline with milestones, pricing options, risk mitigation, next steps
5. Flags anything it couldn't confidently fill—usually specific technical architecture decisions or custom pricing tiers

**My review process:** I open the Notion page, verify the technical approach matches how I'd actually build it, adjust pricing if the budget signals were ambiguous, add one personal detail (referencing something specific the client said), and send. Takes 12–18 minutes.

**Honest trade-off:** The agent sometimes invents a milestone that sounds plausible but doesn't match my actual workflow. I caught one last month that included "Week 3: Kubernetes cluster setup" for a project that was clearly a simple Rails monolith. Now I have a validation step that cross-references the proposed tech stack against a known-good list before the draft lands in Notion.

## Agent 2: Scope Clarification & Change Order Detection (Saves 3–4 Hours/Week)

Clients send vague requests. "Can we add a dashboard?" "Make it faster." "We need SSO."

This agent monitors my project email threads (via Gmail API with label filtering). When it detects a request that could be scope creep—or legitimate clarification—it:
1. Pulls the original signed SOW from Notion
2. Compares the request against deliverables, exclusions, and assumptions
3. Drafts a response with three options: "In scope, here's the timeline impact," "Out of scope, here's a change order estimate," or "Need clarification, here are specific questions"
4. Saves the draft in my Gmail drafts folder with a "[AGENT DRAFT]" prefix

I review each morning. About 70% go out with minor edits. The rest I rewrite entirely because the nuance requires relationship context the agent doesn't have.

**Concrete example:** A client asked for "real-time notifications." The agent correctly flagged this as out of scope (original SOW specified email digests) and drafted a change order for WebSocket infrastructure + 2 weeks. I added the specific Pusher vs. ActionCable trade-off discussion and sent. Client approved same day.

## Agent 3: Weekly Status Reports (Saves 2 Hours/Week)

Every Friday 4 PM, this agent:
1. Pulls my time entries from Harvest for each active project
2. Queries GitHub for commits, PRs merged, issues closed per repo
3. Checks Linear for ticket movement
4. Generates a one-page status per project: what shipped, what's in progress, blockers, decisions needed, next week's focus
5. Creates a Notion page and emails me the link

I add one paragraph of "strategic context" (client politics, upcoming risks, relationship notes) and forward to stakeholders. The data aggregation alone used to take me 90 minutes.

## Agent 4: Invoice Generation & Follow-Up (Saves 1.5 Hours/Week)

Trigger: Calendar event "Invoice [Client]" or manual Slack command `/invoice @client`.

The agent:
1. Pulls approved time entries from Harvest for the billing period
2. Applies the correct rate card (stored in a Google Sheet I update quarterly)
3. Generates a PDF via a branded HTML template
4. Creates the invoice in Xero via API
5. Emails it to the client's AP contact (from a contacts sheet)
6. Sets a 14-day reminder in my Todoist if unpaid

**Limitation:** I still manually handle net-30 vs. net-45 negotiations and late-fee conversations. The agent doesn't know which clients are strategic enough to warrant flexibility.

## The Orchestration Layer: How They Talk to Each Other

I didn't build four isolated scripts. They share a **context store**—a PostgreSQL database with tables for `clients`, `projects`, `communications`, `decisions`, and `artifacts`.

When the proposal agent creates a new project entry, it populates `projects` with the agreed scope, rate, timeline, and key contacts. The status agent reads from `projects` to know which GitHub repos and Linear teams belong to which client. The invoice agent reads `projects` for rate cards and billing cycles.

This means when I update a project's rate in the Google Sheet, the next invoice reflects it automatically. When I add a new repo to a project in Notion, the status agent picks it up next Friday.

## What I'd Build Next (And What I Won't)

**Next:** A code review agent that runs on every PR, checks against our team style guide, flags security patterns, and posts a summary to the PR. I have the prompt library ready—just need to wire the GitHub App permissions.

**Won't build:** Client-facing chat agents. I tried a prototype that answered "when will feature X be done?" by querying Linear and GitHub. It hallucinated dates 30% of
