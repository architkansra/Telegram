# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring Parts of Freelancing (And Where They Still Fail Me)

I've been freelancing for seven years. The last eighteen months, I've offloaded about 40% of my billable admin work to AI agents. Not chatbots—agents that can chain tools, maintain context across sessions, and execute multi-step workflows without me babysitting them.

Here's the actual setup, what it costs, and where it still falls short.

## The Stack I Actually Run

**Primary agent framework:** LangGraph (self-hosted on a $6/month DigitalOcean droplet)  
**LLM backbone:** Claude 3.5 Sonnet via API (~$180/month at my volume)  
**Tool integrations:** Gmail API, Google Calendar, Notion, Stripe, Upwork API, Linear  
**Orchestration:** Cron jobs + webhook triggers from Zapier ($29/month plan)

Total hard costs: ~$215/month. I bill that back inside two hours of client work.

## Agent 1: Proposal Drafting ("ProposalBot")

**Trigger:** New Upwork/LinkedIn lead webhook → creates Linear ticket → agent wakes up

**What it does:**
1. Pulls the job description + client history from Upwork API
2. Checks my Notion database of 47 past proposals for similar projects
3. Drafts a customized proposal using my voice samples (stored as few-shot examples)
4. Calculates pricing based on my historical rate card + scope complexity heuristic
5. Posts draft to Linear for my review with "Approve/Edit/Reject" buttons

**Time saved:** 25-35 minutes per proposal. I review ~3 per week.

**The catch:** It hallucinates technical details about 15% of the time—wrong framework versions, invented API endpoints. I catch these in review, but if I didn't, I'd look incompetent. The agent *cannot* verify technical accuracy against live documentation.

## Agent 2: Invoice & Payment Chasing ("CashFlow")

**Trigger:** Stripe webhook (invoice.created, invoice.payment_failed) + weekly cron (Mondays 9am)

**What it does:**
- Generates invoices from Linear ticket time entries (I log time in Linear, it pulls via API)
- Sends via Gmail API with customized templates per client
- On payment failure: waits 3 days, sends polite nudge, waits 5 more, sends firmer nudge, flags in Linear for me to call
- Reconciles Stripe payouts against expected amounts monthly

**Time saved:** ~3 hours/month of awkward email follow-ups.

**The catch:** It can't negotiate. When a client disputes scope, the agent escalates to me immediately. I've had two cases where the agent's automated nudge annoyed a client enough they replied "stop emailing me"—I had to repair the relationship personally.

## Agent 3: Context Prep ("BriefingBot")

**Trigger:** Calendar webhook (event.start - 30 minutes)

**What it does:**
1. Pulls attendee emails, company domain, LinkedIn profiles via Apollo API
2. Searches my Notion for past interactions, deliverables, open tickets
3. Compiles a one-pager: client history, current project status, known blockers, suggested talking points
4. Pushes to my phone via Pushover notification + opens in Notion mobile

**Time saved:** 10-15 minutes of frantic pre-meeting scanning.

**The catch:** It only knows what's in my systems. If I forgot to log a Slack decision in Notion, the agent doesn't know. Garbage in, garbage out.

## Agent 4: Code Review Prep ("PRBot")

**Trigger:** GitHub webhook (pull_request.opened, pull_request.synchronize)

**What it does:**
1. Fetches diff, runs static analysis (ESLint, TypeScript, my custom rules)
2. Checks against my team's architecture decision records in Notion
3. Generates review comments: style nits, potential bugs, architecture violations, test gaps
4. Posts as GitHub review (not comments—review, so it's dismissible)
5. Summarizes risk level in Linear ticket

**Time saved:** Catches ~60% of the issues I'd find manually. I still do a deep read, but I start from "here are the 8 things to look at" instead of zero.

**The catch:** False positives on architecture violations ~20% of the time. The agent doesn't understand *intent*—it pattern-matches against ADRs. I've learned to skim its "architecture concern" comments first; half are noise.

## The Workflow That Ties It Together

I don't use a monolithic agent. Each agent is a separate LangGraph graph with its own state, tools, and error handling. They share a PostgreSQL database for cross-agent context (client profiles, project history, my preferences).

**Shared memory schema (simplified):**
```sql
client_profiles (
  id, email, company, rate_card_id, communication_style, 
  payment_terms, slack_channel, notion_project_page
)
project_context (
  id, client_id, linear_project_id, github_repo, 
  tech_stack, current_phase, open_blockers
)
my_preferences (
  key, value -- e.g., "max_proposal_length": "400_words"
)
```

This lets ProposalBot know the client's payment history (from CashFlow) and BriefingBot know the current blockers (from project_context updated by PRBot).

## Honest Numbers After 18 Months

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Admin hours/week | 8-10 | 3-4 |
| Proposal turnaround | 2-4 hours | 20-35 min |
| Invoice-to-payment avg | 31 days | 19 days |
| Pre-meeting prep | 15 min | 2 min |
| Code review time | 45 min/PR | 25 min/PR |
| **Monthly cost** | $0 | **$215** |
| **Revenue impact** | baseline | **+~$1,800/mo** (reclaimed billable hours) |

The revenue impact assumes I fill reclaimed hours with billable work at my average rate. Some months I don't—that's on me, not the agents.

## The Limitation No One Talks About

**Agents calcify your process.**

When I built these, I encoded *how I worked in 2023*. Six months later, I changed my proposal structure. Three months after that, I switched time-tracking tools. Each change required rewriting agent logic, updating schemas, retesting. The agents became
