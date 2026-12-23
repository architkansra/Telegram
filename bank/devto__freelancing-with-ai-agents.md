# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Three years ago I was turning down projects because I couldn't keep up with the administrative overhead. Proposals, onboarding docs, status reports, invoice follow-ups, scope change negotiations—the non-billable hours were eating 15 hours a week. Now that same workload takes me about six hours, and the difference is almost entirely AI agents handling structured, repeatable tasks.

Here's the system I built, what it actually costs, and where it still falls short.

## The Agent Architecture I Actually Use

I don't use a single "AI assistant." I run four specialized agents, each with a distinct prompt file, tool access, and output format. They run locally via a simple Python orchestrator I wrote—no expensive platforms, no per-agent fees.

### 1. Proposal Agent
**Input:** Client brief (pasted text or PDF), my rate card, my portfolio index (a JSON file with project summaries, tech stacks, outcomes).
**Tools:** Reads my rate card, portfolio index, and a template library (Markdown files).
**Output:** A complete proposal draft in Google Docs format, including timeline, milestones, payment schedule, and three relevant case studies pulled from the portfolio index.

**Prompt core:** "You are a senior technical proposal writer. Match the client's stated problem to my demonstrated experience. Use only projects from the portfolio index. Quote rates exactly from the rate card. Flag any scope ambiguity as a 'clarification needed' section."

**Time saved:** 45 minutes per proposal → 8 minutes review + edit.

### 2. Onboarding Agent
**Input:** Signed contract, client contact info, project repo access (if applicable).
**Tools:** Creates Notion workspace from template, generates Slack channel invite links, drafts welcome email, sets up Linear project with milestones synced from proposal.
**Output:** All assets created, links compiled in a single "onboarding complete" note.

**Prompt core:** "You are a project operations coordinator. Follow the onboarding checklist exactly. Do not improvise steps. If a tool API fails, note the failure and continue."

**Time saved:** 90 minutes → 12 minutes (mostly waiting on API calls).

### 3. Status Report Agent
**Input:** Linear project board (via API), Git commit log (last 7 days), my weekly bullet points (raw notes I dictate Friday afternoon).
**Tools:** Reads Linear, GitHub API, my notes file.
**Output:** Client-ready status report: executive summary, completed tickets, in-progress with blockers, next week's focus, risk flags.

**Prompt core:** "You are a technical project manager writing for a non-technical stakeholder. Translate commit messages into business outcomes. Never expose internal ticket IDs. Flag any ticket stuck >3 days as a risk."

**Time saved:** 30 minutes/week → 5 minutes review.

### 4. Invoice & Collections Agent
**Input:** Approved milestones (from Linear), rate card, payment terms, client AP contact.
**Tools:** Generates PDF invoice via Stripe API, sends email with payment link, schedules follow-up reminders at day 15, 30, 45.
**Output:** Invoice sent, reminders queued, payment status logged to Airtable.

**Prompt core:** "You are an accounts receivable clerk. Be polite but firm. Never threaten. Escalate to me only after 45 days unpaid."

**Time saved:** 20 minutes/invoice → 2 minutes (verify amount, hit send).

## The Orchestrator (It's 200 Lines of Python)

```python
# agents/orchestrator.py
import subprocess, json, os
from pathlib import Path

AGENTS = {
    "proposal": "agents/proposal_agent.py",
    "onboarding": "agents/onboarding_agent.py",
    "status": "agents/status_agent.py",
    "invoice": "agents/invoice_agent.py",
}

def run_agent(name, input_data):
    script = AGENTS[name]
    result = subprocess.run(
        ["python", script, json.dumps(input_data)],
        capture_output=True, text=True, timeout=120
    )
    if result.returncode != 0:
        return {"error": result.stderr}
    return json.loads(result.stdout)

# Each agent script reads stdin, writes JSON to stdout.
# Shared context (rate card, portfolio) lives in /context as JSON.
```

Each agent is a standalone script. They share context via a `/context` directory (rate_card.json, portfolio_index.json, templates/). No database, no message queue, no framework overhead. I trigger them manually from a terminal alias or a Raycast script. Total monthly compute cost: ~$12 in API calls (GPT-4o-mini for drafting, GPT-4o for final polish on proposals).

## Concrete Results After 18 Months

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Non-billable hours/week | 15 | 6 |
| Proposal turnaround | 2-3 days | 4 hours |
| Onboarding completion | 1 day | 2 hours |
| Late invoice rate | 22% | 4% |
| Client satisfaction (NPS) | 68 | 79 |

The NPS jump surprised me. Clients notice when proposals arrive fast, onboarding is smooth, and status reports actually make sense to their PMs.

## The Honest Limitation

**Agents cannot handle ambiguity.**

When a client says "make the dashboard feel more premium," my proposal agent flags it as a clarification needed. My status agent cannot interpret that feedback into a Linear ticket. I still spend 2-3 hours a week on calls translating vague requests into scoped work. The agents amplify my execution; they don't replace my judgment.

I tried giving the proposal agent a "creative interpretation" mode once. It invented a $40k scope item the client never asked for. Took me two calls to walk it back. Now the agents are strictly deterministic: they only assemble, format, and route. They never decide.

## What You Need to Replicate This

1. **Structured data.** Rate card, portfolio, templates must be machine-readable (JSON/Markdown). If yours live in PDFs or your head, start there.
2. **API access.** Linear, GitHub, Notion, Stripe, Gmail/Outlook. If your tools lack APIs, the agents hit a wall.
3. **Prompt discipline.** Each agent prompt is version-controlled. I test changes against a "golden set" of 20 past inputs before deploying.
4. **Review habit.** I never send agent output unread. The 5-15 minute review is non-negotiable.

## Start Small

Pick your highest-volume, lowest-judgment task. For me it was status reports. Build
