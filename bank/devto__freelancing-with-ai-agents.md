# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,200 hours. Roughly 480 of those hours never touched my keyboard.

I'm not talking about ChatGPT prompts. I mean actual agents—autonomous loops that plan, execute, verify, and iterate without me babysitting them. They draft proposals, refactor legacy codebases, generate test suites, and even negotiate scope changes via email drafts I approve with one click.

Here's the system that works, the tools that actually deliver, and where it still breaks.

---

## The Architecture: Three Layers, Not One Magic Bot

Most freelancers try to stuff everything into a single prompt. That fails. My setup separates concerns:

**Layer 1: Orchestration (n8n + custom Python)**
This is the brain. It watches my inbox, GitHub webhooks, Linear tickets, and Calendly events. When a trigger fires—new lead, PR opened, deadline approaching—it spins up the right agent with the right context.

**Layer 2: Specialized Agents (LangGraph + Claude 3.5 Sonnet / GPT-4o)**
Each agent has a single job and a strict contract:
- **Proposal Agent**: Reads RFP, checks my Notion rate card, pulls relevant case studies from my portfolio database, outputs a Google Doc with tracked changes
- **Code Agent**: Clones repo, runs static analysis, writes failing tests first, implements fix, runs CI, pushes branch, opens PR with summary
- **QA Agent**: Spins up Playwright, runs visual regression against Chromatic baselines, reports diffs with screenshots
- **Admin Agent**: Categorizes expenses, drafts invoices in FreshBooks, follows up on net-30 payments after day 31

**Layer 3: Human Gates (Slack + Linear)**
Every agent output lands in a `#agent-review` channel with an approve/reject button. I review 15-20 items each morning with coffee. Average review time: 3 minutes per item.

---

## Concrete Numbers From My Last Quarter

| Metric | Before Agents | After Agents | Delta |
|--------|---------------|--------------|-------|
| Proposal turnaround | 4-6 hours | 45 minutes | -87% |
| Bug fix cycle (simple) | 2-3 hours | 35 minutes | -80% |
| Test coverage on new features | 62% | 91% | +29pp |
| Invoice collection time | 38 days | 22 days | -42% |
| My billable coding hours | 65% | 78% | +13pp |

The proposal agent alone saved me ~120 hours last quarter. It pulls from a Notion database of 47 past proposals, 12 case studies, and my current rate card. It knows which clients prefer fixed-price vs. retainer, which industries need HIPAA language, which want weekly standups baked in.

---

## The Stack I Actually Pay For

**Core (monthly):**
- n8n Cloud Pro: $50/month (self-hosted on Railway, $5/month)
- Anthropic API: ~$180/month (Claude 3.5 Sonnet, ~1.2M tokens)
- OpenAI API: ~$90/month (GPT-4o for structured output, embeddings)
- LangGraph Cloud: $100/month (managed state, human-in-the-loop)
- Linear + GitHub + Slack: already in my stack

**Infrastructure:**
- Railway for n8n + custom Python workers: $25/month
- Chromatic (visual regression): $150/month (team plan, worth it)
- Playwright on GitHub Actions: included in my plan

**Total: ~$600/month.** I recover that in the first billable hour saved.

---

## A Real Workflow: "Fix the Checkout Bug" Ticket Lands

1. **Linear webhook** fires → n8n catches it
2. **Context builder** pulls: repo URL, branch strategy, CI config, last 5 PRs, linked Figma spec
3. **Code Agent** spins up:
   - Clones repo, runs `npm ci && npm test` (baseline)
   - Reads error logs from Sentry link in ticket
   - Writes failing test reproducing the bug
   - Implements fix (usually 1-3 files)
   - Runs full test suite + typecheck + lint
   - Pushes branch `agent/fix-checkout-race-condition-<ticket-id>`
   - Opens PR with: summary, test output, risk assessment, rollback plan
4. **QA Agent** triggers on PR open:
   - Spins up preview deployment
   - Runs 47 Playwright specs against it
   - Compares screenshots to Chromatic baselines
   - Posts visual diff report in PR comments
5. **I get Slack notification** with approve/reject buttons
6. **One click approve** → auto-merges, deploys to staging, moves ticket to "Ready for Review"

My median touch time: 4 minutes. The agent does 95% of the work.

---

## Where It Breaks: The Honest Limitation

**Agents cannot navigate ambiguous human dynamics.**

Last month a client's PM sent a vague Slack: "The dashboard feels slow, can we make it snappier?" My agent opened a PR adding React.memo and useMemo to three components. Technically correct. Completely missed the point—the real issue was an unindexed PostgreSQL query hitting 12-second latency on their production dataset.

The agent saw "frontend performance" because that's what the ticket implied. It didn't have access to their RDS metrics, didn't know to ask for query plans, didn't understand the organizational context that the PM would never approve a backend sprint.

I caught it in review. But if I'd been sick that day? The client gets a "fix" that doesn't solve their problem, trust erodes, and I look like I'm automating incompetence.

**Trade-off: Speed for judgment.** Agents excel at well-defined, repeatable tasks with clear success criteria. They fail at:
- Interpreting vague stakeholder requests
- Making architectural decisions with long-term consequences
- Navigating office politics or hidden requirements
- Knowing when *not* to build something

I now tag every ticket: `agent-ready` or `human-only`. About 60% qualify for agents. The rest stay on my plate.

---

## Getting Started Without Drowning

Don't build the full stack at once. My path:

**Week 1:** One n8n workflow. Trigger: new GitHub issue with label `agent:proposal
