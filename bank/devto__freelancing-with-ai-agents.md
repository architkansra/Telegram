# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. Last year, I started delegating specific tasks to AI agents—not chat prompts, but actual multi-step workflows that run without me babysitting them. The result: I bill the same hours, but I spend 40% less time on the work that used to drain me.

Here's the system, the tools, and where it breaks.

## What I Mean by "AI Agent"

Not ChatGPT. Not a prompt library. An agent is a defined workflow: input → reasoning → tool use → output → validation → handoff. I build them in n8n (self-hosted) and LangGraph (for the complex ones). Each agent has a single job description, a success criteria, and a fallback path when it fails.

Example: my "PRD-to-Tasks" agent takes a product requirements document, breaks it into linear tickets with acceptance criteria, estimates story points using my historical velocity data, and pushes them to Linear. I review the output once. It saves me 90 minutes per project kickoff.

## The Four Agents I Run in Production

### 1. Discovery Call → Scope Document
**Trigger:** Calendly webhook fires after a discovery call ends.
**Flow:** 
- Downloads the Zoom recording via API
- Whisper transcribes (local, GPU)
- LLM extracts: business problem, success metrics, constraints, budget signals, timeline, decision-makers
- Cross-references my Notion template for "red flag phrases" (scope creep indicators, budget mismatches)
- Outputs a scoped proposal draft in my Google Docs folder with pre-filled pricing tiers
- Sends me a Slack notification with the doc link and a "confidence score" (0-100)

**Time saved:** 45 minutes per call. **Accuracy:** 92% of sections need zero edits. The 8% are usually budget nuances the transcript missed.

### 2. Code Review → Actionable Feedback
**Trigger:** GitHub PR opened on repos labeled `client-work`.
**Flow:**
- Fetches diff, linked Linear ticket, and the repo's contributing guide
- Runs static analysis (ESLint, TypeScript, SonarQube rules via MCP)
- LLM reviews for: security issues, performance anti-patterns, deviation from team conventions, test coverage gaps
- Formats comments as: "File:Line — Issue — Suggested fix — Severity (blocker/warning/nit)"
- Posts as a review comment; tags me only on blockers

**Time saved:** 20-60 minutes per PR depending on size. **Limitation:** It misses architectural context across repos. I still do a 5-minute manual pass on anything touching auth, payments, or data migrations.

### 3. Invoice → Payment Tracking → Follow-up
**Trigger:** Stripe webhook on `invoice.payment_failed` or net-30 due date reached.
**Flow:**
- Checks Notion CRM for client contact, payment terms, relationship tier
- Drafts email in my voice (trained on 200+ sent emails) with specific invoice details
- Sends via Gmail API with tracking pixel
- Logs attempt in Notion; escalates to me on Slack after 2 failed attempts
- Auto-reconciles when payment hits Stripe

**Time saved:** ~3 hours/month. **Trade-off:** One client replied "this feels automated" on the second follow-up. I now exclude tier-1 clients (retainer > $5k/mo) from auto-follow-up.

### 4. Deploy → Smoke Test → Status Report
**Trigger:** Vercel/Netlify deploy webhook on `production` branch.
**Flow:**
- Runs Playwright smoke suite (5 critical paths: auth, checkout, dashboard load, API health, webhook receipt)
- Captures screenshots, performance metrics (LCP, TTI), console errors
- Compares against baseline thresholds stored in Notion
- Generates a one-page PDF: green/red per path, regression flags, deploy URL, commit SHA
- Emails client stakeholder + posts to #deployments Slack

**Time saved:** 15 minutes per deploy. **Value:** Clients see professional ops without me staying up for 11 PM releases.

## The Stack (Specific Versions)

| Component | Tool | Why |
|-----------|------|-----|
| Orchestration | n8n 1.28.1 (self-hosted on Hetzner CX42) | Visual debugging, webhook native, no per-execution cost |
| LLM routing | LangGraph 0.1.20 (Python) | Stateful multi-agent, human-in-the-loop checkpoints |
| Transcription | faster-whisper large-v3 (local RTX 4090) | $0 marginal cost, 98% accuracy on technical calls |
| Code analysis | MCP servers for ESLint/TypeScript/Sonar | Real tool output, not LLM hallucination |
| Vector search | Qdrant 1.8.0 (local) | Client context, past PRDs, style guides |
| Monitoring | Grafana + Loki on same box | See every agent run, latency, failure rate |

Total infrastructure: ~$65/month. Beats $400+/month for managed equivalents.

## How I Validate Before Trusting

Every agent goes through three gates before production:

1. **Shadow mode** — Runs on real inputs, outputs to a private Notion DB. I compare side-by-side for 20 runs. Target: <5% critical error rate.
2. **Canary client** — One low-risk client gets the agent output. I review every output for two weeks.
3. **Rollback trigger** — Each agent has a "kill switch" webhook. One POST disables it instantly. I've used it twice: once when the invoice agent emailed a draft to the wrong contact (template variable collision), once when the code review agent hallucinated a security issue on a generated file.

## The Honest Limitation

Agents amplify my *judgment*, they don't replace it. The PRD-to-Tasks agent produces perfect Linear tickets—but only because I spent 40 hours curating the examples it learns from, and I still rewrite the acceptance criteria on complex features. The invoice agent saves hours—but it can't negotiate a late payment with a founder who's avoiding me. That conversation still needs me.

The trap: building agents for work you don't understand well enough to specify the success criteria. I wasted three weeks on a "client health score" agent before realizing I couldn't define what "healthy" meant across five different engagement models. Deleted it. Moved on.

## Starting Point If You Want This

Don't build a framework. Pick **one** repetitive task that:
- Happens at least weekly
- Has clear input/output
