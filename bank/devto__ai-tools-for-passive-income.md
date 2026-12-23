# AI tools for passive income

# How I Built a $400/Month Passive Income Stack Using AI Tools (And Where It Actually Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same repetitive tasks across three side projects.

Twelve months later, the stack runs with about two hours of maintenance per month and deposits roughly $400 into my business account. Here's the actual architecture, the tools that earned their keep, and the one thing nobody mentions in the "AI passive income" tutorials.

## The Stack That Actually Works

### Content Generation: Claude + Custom Prompts → Ghost CMS

I write technical tutorials for developers. The old workflow: research → outline → draft → edit → format → publish. Four to six hours per article.

The new workflow: I feed Claude a detailed prompt template with my voice guidelines, target audience, and structure requirements. It produces a 2,500-word draft in 90 seconds. I spend 20 minutes editing, 10 minutes formatting in Ghost, hit publish.

**Numbers:** 12 articles/month → 3 hours total vs. 48 hours previously. Traffic grew 340% because consistency compounded.

**The prompt template lives in a Notion database.** Each article gets a row with: target keyword, audience level, desired word count, competitor URLs to differentiate from, and my "voice rules" (no hedging, concrete examples, one personal story per piece).

### Code Generation: Cursor + GitHub Actions → Digital Products

I maintain three micro-SaaS tools. Two are Chrome extensions, one is a CLI utility. Combined MRR: $280.

Cursor writes 70% of the code now. But the real leverage is GitHub Actions. Every push to main triggers: tests → build → package → publish to Chrome Web Store / npm / Gumroad. Zero manual releases in eight months.

**Specific example:** The CLI tool needed OAuth integration for a new API. Cursor wrote the auth flow, the token refresh logic, and the test suite in one session. I reviewed, merged, and the Action deployed v2.1.0 while I made coffee.

### Customer Support: GPT-4o + Zendesk Macros → 90% Automation

The Chrome extensions generate 15-20 support tickets/week. Most are "how do I..." or "it's not working on [site]."

I built a small Node service that:
1. Receives webhook from Zendesk
2. Feeds ticket content + my knowledge base to GPT-4o with a strict system prompt
3. Returns either a draft reply (for my 30-second review) or an auto-resolve tag

**Result:** 87% of tickets resolve without me typing a word. The 13% that escalate are genuine bugs or edge cases worth my attention.

**Cost:** ~$12/month in API calls. Saves 5-6 hours/week.

### Analytics & Optimization: PostHog + Custom SQL → Product Decisions

PostHog's free tier covers my event volume. I export to BigQuery (also free tier) and run weekly queries that answer: which features drive retention, where users drop off, what correlates with upgrades.

One query revealed: users who trigger "export" event within 48 hours of signup have 4.2x higher LTV. Added an onboarding tooltip pointing to export. Conversion lifted 23%.

## The Honest Limitation Nobody Talks About

**AI degrades silently.**

My Claude prompt template worked beautifully for six months. Then traffic plateaued. I investigated and found: the model had subtly shifted toward more generic intros, fewer specific code examples, more hedging language. The prompt hadn't changed. The model had.

Same with Cursor. A VS Code update changed how it indexes my codebase. Suddenly it started hallucinating imports that didn't exist. Took me three days to notice because the code *looked* right and passed tests—it just imported a utility function I'd deleted two weeks prior.

**The maintenance tax is real.** I spend ~4 hours/month just re-validating prompts, re-testing automated workflows, and catching silent degradations. If I stop, the stack rots in 6-8 weeks.

This isn't "set and forget." It's "build once, audit forever."

## The Actual Monthly Breakdown

| Component | Time/Month | Cost/Month | Revenue Attribution |
|-----------|------------|------------|---------------------|
| Content (12 articles) | 3 hrs | $20 (Claude Pro) | $120 (affiliate + sponsorships) |
| Code maintenance | 2 hrs | $20 (Cursor Pro) | $280 (SaaS MRR) |
| Support automation | 0.5 hrs | $12 (OpenAI API) | Retention value |
| Analytics & optimization | 1 hr | $0 (free tiers) | Product improvements |
| **Prompt/audit maintenance** | **4 hrs** | **$0** | **Prevents decay** |
| **Total** | **10.5 hrs** | **$52** | **~$400** |

## What I'd Tell My Past Self

1. **Start with one workflow, not the stack.** I tried building all four simultaneously. Failed twice. The third attempt: content only. Mastered that. Then added code. Then support. Then analytics.

2. **Version your prompts like code.** Every prompt lives in git with commit messages: "v2.3 - added constraint against generic intros after Q3 traffic dip." Rollback is a git checkout away.

3. **Build observability into automation.** The support bot logs every decision (auto-resolve vs. draft vs. escalate) with confidence scores. I review the low-confidence bucket weekly. Without this, you're flying blind.

4. **Charge for the output, not the tool.** Nobody cares I use AI. They care the tutorial solves their problem, the extension works, the support reply actually helps. The moment AI output quality drops, revenue follows—regardless of how clever the pipeline is.

## The Stack in One Diagram

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Ideas     │────▶│   Claude    │────▶│    Ghost    │
│  (Notion)   │     │  (prompt v3)│     │   (CMS)     │
└─────────────┘     └─────────────┘     └─────────────┘
                           │
                           ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Codebase   │◀───│   Cursor    │────▶│ GitHub      │
│  (monorepo) │     │  (agent)    │     │ Actions     │
└─────────────┘     └─────────────┘     └─────────────┘
                           │
                           ▼
┌─────────────┐     ┌─────────────�
