# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work (And Where They Still Fall Short)

I've been freelancing for seven years. The last eighteen months, I've quietly replaced about 60% of my non-billable admin work with a small fleet of AI agents. Not chatbots. Agents—systems that take a goal, break it into steps, execute across tools, and hand me a result.

Here's the actual setup, what it costs, where it saves me hours, and the one place I still have to step in manually.

---

## The Stack (And What It Costs)

**Core orchestration:** n8n self-hosted on a $6/month DigitalOcean droplet. I tried Zapier and Make first—hit the 10k task/month ceiling in week three. n8n's fair-code license means I own the infrastructure and pay only for compute.

**LLM routing:** OpenRouter as the gateway. I route different task types to different models:
- GPT-4o-mini for classification, extraction, formatting ($0.15/1M input tokens)
- Claude 3.5 Sonnet for code review, technical writing, complex reasoning ($3/1M input)
- Local Llama 3.1 70B via Ollama for anything with client data that can't leave my machine (free after hardware)

**Memory/context:** PostgreSQL + pgvector for long-term memory. Each agent has a persistent namespace—client preferences, project glossaries, past decisions. No more re-explaining the same style guide every project.

**Tool access:** Custom n8n nodes wrapping APIs I actually use: GitHub, Linear, Notion, Slack, Gmail, Stripe, Upwork's private API (reverse-engineered, fragile, but functional).

**Monthly burn:** ~$47 (droplet + OpenRouter credits). Replaces roughly 25 hours of $75/hr admin time. Do the math.

---

## Agent 1: Lead Triage & Qualification

**Trigger:** New message in Upwork/email/LinkedIn webhook → n8n webhook endpoint.

**Flow:**
1. Extract: client name, project description, budget signals, timeline, tech stack mentions
2. Classify: `high_intent` / `tire_kicker` / `wrong_stack` / `spam`
3. Enrich: cross-reference domain against BuiltWith, check company size via Clearbit free tier, look for red flags in phrasing ("quick fix," "simple website," "exposure")
4. Score: 0-100 based on weighted criteria I tuned over 200+ leads
5. Output: Notion database entry + Slack DM with summary, score, suggested response template

**Result:** I open Slack, see "Score: 87 — React/Node, $15k budget, 6-week timeline, decision-maker." I reply with a semi-custom template in 90 seconds. Before: 15-20 minutes per lead reading, researching, drafting.

**Numbers:** 340 leads processed last quarter. 23 converted. False positive rate (high score, bad fit): ~8%. False negative rate (low score, would've converted): ~3%—mostly referrals with vague initial messages.

---

## Agent 2: Proposal Drafting

**Trigger:** I tag a Notion lead entry `#draft-proposal`.

**Flow:**
1. Pull: lead data, my relevant case studies (vector search on project embeddings), rate card, standard terms
2. Generate: three-tier proposal (core / recommended / stretch) with specific deliverables, timeline, payment schedule
3. Inject: client-specific language mirroring their job post phrasing, tech stack callouts, risk mitigations for their stated constraints
4. Output: Google Doc in my "Proposals" folder, comment-ready

**My edit pass:** 5-8 minutes. Mostly adjusting scope boundaries and swapping one case study for a more relevant one. The agent writes 85% of the words.

**Trade-off:** It occasionally hallucinates a deliverable I didn't intend. Caught two "ongoing maintenance included" slips last month before sending. Always read the scope section line by line.

---

## Agent 3: Project Onboarding & Context Pack

**Trigger:** Signed contract webhook (DocuSign → n8n) or manual Notion status change.

**Flow:**
1. Create: Linear project with epic/tasks from proposal scope
2. Generate: `CONTEXT.md` in the repo — architecture decisions, coding standards, deployment flow, environment variables, contact escalation path
3. Spin up: Preview environment (Railway/Render via API), seed database, configure secrets from 1Password CLI
4. Notify: Slack channel created, client added to shared Notion workspace with read-only scope view
5. Schedule: Recurring standup reminder, bi-weekly demo calendar invite

**Time saved:** ~3 hours per project. The `CONTEXT.md` alone used to take me 45 minutes to write fresh.

**Limitation:** The agent can't negotiate access to client infra. I still hop on a 15-min call to get VPN creds, AWS roles, staging DB dumps. That human handshake is also where I catch scope drift early.

---

## Agent 4: Code Review & PR Summaries

**Trigger:** PR opened on `main` or `staging` branch.

**Flow:**
1. Fetch: diff, linked Linear ticket, related files (via GitHub API + embedding similarity)
2. Review: Claude 3.5 Sonnet runs through a checklist I encoded — security (secrets, SQLi, XSS), performance (N+1, missing indexes), maintainability (naming, coupling, test coverage gaps), accessibility (ARIA, semantic HTML)
3. Output: Inline comments on PR + summary posted to Linear ticket + Slack thread

**My config:** 120-line system prompt with project-specific patterns (e.g., "we use Zod for validation, never class-validator," "API responses follow `{ data, meta, errors }` envelope").

**Accuracy:** Catches ~70% of what I'd flag manually. Misses: architectural coupling across services, business logic edge cases only a domain expert knows. I still do a 10-minute human pass on every PR.

**Cost:** ~$0.08 per PR. Worth it for the baseline hygiene.

---

## Agent 5: Invoice & Payment Chasing

**Trigger:** Cron (1st and 15th) + Stripe webhook on `invoice.payment_failed`.

**Flow:**
1. Generate: Invoice from Linear time entries (harvested via Toggl API) + fixed-fee milestones
2. Send: Stripe invoice + email via Resend (branded, tracked)
3. Monitor: Payment status webhook updates Notion
4. Escalate: Day 3 un
