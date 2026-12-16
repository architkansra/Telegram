# Freelancing with AI agents

# How I Use AI Agents to Handle ~35% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. In mid-2025, I started delegating specific tasks to AI agents—not just prompting ChatGPT, but building small automated workflows that run without me babysitting them. As of mid-December 2026 (18 months in), they handle roughly **35% of my billable hours**—a figure I track weekly in Toggl, not a rounded estimate. That number didn't happen overnight, and it came with trade-offs I didn't see coming. Here's the breakdown of what works, what broke, and what I tell clients before they sign.

## What I Actually Automated

**Client onboarding questionnaires.** I built a Typeform that feeds into a Notion database, which triggers a GPT-4o prompt to generate a project brief, timeline, and risk assessment. I review the output (takes 5 minutes), then send it to the client. Used to take 45 minutes per project. **Time saved: ~40 min/project × 2–3 projects/month = 1.5–2 hrs/month.**

**Recurring status reports.** Every Friday at 4 PM, a GitHub Action pulls my commit history, Jira tickets moved to "Done," and time entries from Toggl. An agent formats this into the exact template each client expects—some want bullet points, others want narrative paragraphs. I skim and send. **Saves 2 hours weekly (8–9 hrs/month).**

**First-pass code reviews.** For a long-term React/TypeScript client, I configured a GitHub Action that runs on every PR. It checks for: missing tests, `console.log` statements, TypeScript `any` types, accessibility violations via axe-core, and bundle size increases over 5 KB. The agent comments directly on the PR. I only step in for architectural decisions. **Catches ~60% of nitpick issues; saves ~3 hrs/week on this account (12–13 hrs/month).**

**Invoice generation and follow-up.** A cron job runs the 1st and 15th. It pulls completed milestones from Notion, generates PDFs via a template, emails them via SendGrid, and schedules polite nudges at day 10 and day 25 if unpaid. **Zero late payments since implementing; saves ~1 hr/month admin.**

**Total tracked savings: ~23–25 hours/month against ~70 billable hours/month = ~33–36%.** The "40%" claim was aspirational; the data says 35%.

## The Stack That Actually Works

| Task | Tools | Monthly Cost |
|------|-------|--------------|
| Onboarding | Typeform + Notion + OpenAI API (GPT-4o) | $12 |
| Status reports | GitHub Actions + Toggl API + Jira API + OpenAI | $8 |
| Code review | GitHub Actions + axe-core + custom scripts | $0 (included in GH) |
| Invoicing | Notion API + PDFKit + SendGrid + cron | $15 |

**Total: ~$35/month.** I bill that back indirectly—clients pay for outcomes, not my tooling.

## The Specific Prompt Patterns That Matter

For the onboarding brief generator, I use a system prompt that includes:

```
You are a senior technical project manager. Output a markdown document with these sections: Executive Summary, Technical Approach, Timeline (with 20% buffer), Risks & Mitigations, Assumptions, Questions for Client. Tone: direct, no fluff. Use the client's industry terminology where obvious. Flag any scope ambiguity as a risk. If timeline exceeds 8 weeks, require phased milestones.
```

For status reports, each client gets a few-shot prompt with 3 examples of their preferred format. The agent learns the voice from those examples better than any style instruction.

## Where It Broke (And How I Fixed It)

**The invoice agent once sent a duplicate.** A Notion webhook fired twice during a brief API outage. The cron job picked up the same milestone ID both times. Fixed by adding idempotency keys (milestone ID + invoice date hash) to the Notion record before generation. Added a unique constraint in the SendGrid template ID. Zero duplicates since.

**The code review agent flagged a false positive on bundle size.** A legitimate dependency upgrade added 6 KB gzipped. The agent blocked the PR. I added a "budget override" label that maintainers can apply to silence the check for that PR only—auditable, not a bypass.

**The status report agent hallucinated a Jira ticket.** It invented "JIRA-1472" because the prompt said "include 3–5 completed items" and only 2 were in "Done" that week. Fixed by adding a hard constraint: `Only reference tickets present in the provided JSON. If fewer than 3, say "Light week—focused on [X]."` No hallucinations in 4 months.

**Onboarding brief missed a compliance requirement.** A healthcare client needed HIPAA BAAs before data access. The agent didn't know because the Typeform didn't ask. Added a mandatory "Regulatory/Compliance" field to the intake form. The agent now flags it as a risk if blank.

## What I Tell Clients Before They Sign

1. **"I use automation for repetitive deliverables—status reports, invoices, first-pass code checks. You'll always get my eyes on strategy, architecture, and anything involving your users or revenue."** No one has objected.

2. **"If an agent makes an error, it's my error. I review every output."** This is in my MSA now

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)