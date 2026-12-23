# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. Last year, I started delegating specific tasks to AI agents—not chatbots, but structured workflows with defined inputs, outputs, and quality gates. Four months in, they handle roughly 40% of my billable hours. Here's exactly how I set it up, what broke, and what I'd do differently.

## The Architecture: Three Agents, One Orchestrator

I don't use a single "AI assistant." I run three specialized agents coordinated by a simple Python orchestrator that lives in a cron job on a $5 DigitalOcean droplet.

**Agent 1: Proposal Drafter**
- Input: Client brief (pasted into a Notion database), my rate card, past winning proposals
- Process: RAG retrieval from my proposal library → structured draft with pricing tiers, timeline, risk mitigation
- Output: Google Doc in my "Review" folder with tracked changes enabled
- Time saved: 45–60 minutes per proposal

**Agent 2: Code Review Prep**
- Input: GitHub PR webhook → diff + linked Jira ticket + repo coding standards markdown
- Process: Static analysis (ruff, eslint, sonarcloud) → LLM pass for logic gaps, security smells, missing tests
- Output: Posted as PR review comments with severity labels; summary posted to Slack
- Time saved: 20–30 minutes per PR

**Agent 3: Status Report Generator**
- Input: Git commits, Linear tickets moved to Done, time entries from Toggl, client meeting notes (Otter.ai transcript)
- Process: Template injection → narrative summary → risk/blocker extraction
- Output: Markdown file committed to a private client repo; email sent via SendGrid
- Time saved: 15 minutes per week per client

The orchestrator is 200 lines of Python. It handles retries, dead letter queues for failed runs, and a SQLite log I can query when something looks off.

## The Prompt Engineering That Actually Matters

Most people over-index on prompt cleverness. What moved the needle for me:

**Few-shot with my actual work.** I exported 50 past proposals, stripped client names, and embedded them as few-shot examples in the proposal drafter's system prompt. The agent learned my structure: problem statement → approach → team (me) → timeline with buffers → pricing with "scope guardrails" → next steps. Before this, it wrote generic agency-speak.

**Explicit negative constraints.** In the code review agent: "Never suggest style changes that ruff already catches. Never flag missing type hints on third-party library calls. Only flag logic that could cause production incidents." This cut false positives from ~40% to ~8%.

**Structured output schemas.** Every agent returns JSON validated against a Pydantic model. The proposal drafter returns `{"sections": [{"heading": "...", "content": "...", "requires_human_review": bool}], "estimated_hours": float, "red_flags": [...]}`. The orchestrator routes `requires_human_review: true` sections to me via Slack with a one-click "approve/edit/reject" button.

## The Quality Gates I Built After Getting Burned

**Gate 1: Confidence threshold.** Each agent calculates a self-reported confidence score (0–1) based on retrieval relevance and token probability. Below 0.75 → human review required. This caught a proposal where the agent hallucinated a Kubernetes migration I'd never done.

**Gate 2: Diff-based regression test.** For code review prep, I keep a labeled dataset of 200 PRs with my actual review comments. Every agent update runs against this set. Precision must stay >85%, recall >70%. If it drops, the deploy blocks.

**Gate 3: Client-facing review.** Zero client-facing output ships without my eyes on it. Proposals, status reports, deliverable summaries—all go through my review folder. The agents produce *drafts*, not final artifacts. This is non-negotiable.

## The Numbers After Four Months

| Metric | Before Agents | After Agents | Notes |
|--------|---------------|--------------|-------|
| Proposals/month | 8 | 14 | Same win rate (~35%) |
| Avg proposal time | 90 min | 35 min | Includes my review |
| PR review prep | 25 min | 5 min | Only complex logic needs me |
| Weekly status reports | 45 min/client | 8 min/client | 3 active clients |
| Billable hours freed | — | ~32/month | Reinvested in deeper work |

The 40% figure comes from: (32 hours freed) / (160 hours typical month) ≈ 20% direct savings, plus the compounding effect of taking on 6 more proposals/month without working weekends.

## The Honest Trade-Off

**Context switching tax is real.** When the proposal drafter flags a section for review, I have to context-switch from whatever deep work I'm doing. If I batch reviews (check Slack every 2 hours), clients get slower turnaround. If I respond immediately, my flow breaks. I settled on a 9 AM / 2 PM / 5 PM review cadence. It works, but it means some proposals sit for 3–4 hours. Two clients have mentioned it. I explain it as "quality gate"—they accept it, but it's a friction point.

Also: the orchestrator droplet went down once for 6 hours due to a DigitalOcean network issue. Three proposals and four status reports queued. I now have a fallback GitHub Action that runs the same logic on a schedule. Redundancy costs $2/month more. Worth it.

## What I'd Build Next (And What I Won't)

**Will build:** A "scope creep detector" that ingests Slack/email threads with clients, compares against the signed SOW, and alerts me when new asks exceed 15% of original scope. The data's there; just need the extraction pipeline.

**Won't build:** Client-facing chatbot. Tempting to let clients "ask the agent" for status, but the liability surface is too high. One hallucinated deadline and I lose trust built over years. I'll keep the human-in-the-loop on all external comms.

## The Stack If You Want to Replicate

- **Orchestrator:** Python + APScheduler + SQLite (or PostgreSQL if you need concurrent runs)
- **LLM:** GPT-4o for proposals/reports, Claude 3.5 Sonnet for code review (better at logic analysis)
- **RAG:** ChromaDB local, embedded with `text-embedding-3-large`
- **Integrations
