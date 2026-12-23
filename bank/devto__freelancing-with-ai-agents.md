# Freelancing with AI agents

# I Run a Freelance Business With 4 AI Agents. Here's the Exact Setup.

Last year I billed 40% more hours than I could actually work. Not by working more — by splitting my freelance business into four specialized AI agents that handle the parts I'm slowest at. This post is the exact setup, what each agent does, and where it broke.

## The Problem I Was Solving

I'm a solo full-stack consultant. My bottleneck was never coding — it was the glue work: scoping calls, writing proposals, formatting deliverables, chasing invoices. I was spending roughly 11 hours a week on non-billable work. At my rate, that's real money left on the table every week.

I tried hiring a VA. It worked for about three months, then the VA quit, and I was back to zero. I tried task managers. They just gave me better lists of things to procrastinate on.

What actually worked was treating AI like a small team of specialists instead of one general assistant.

## Agent 1: The Scoper

**Tool:** Claude with a custom system prompt + a Notion template

This agent joins me on every discovery call — not by transcribing, but by processing my raw notes afterward. I dump bullet points from the call into a form. The scoper outputs:

- A one-paragraph project summary
- A list of assumptions I need to confirm
- A red-flag list (scope creep signals, missing stakeholders, unclear success criteria)
- A suggested timeline with buffer days built in

The trick is the red-flag list. It catches things like "client said 'just a quick change' three times" or "no one mentioned who approves deploys." Those are the landmines that blow up projects.

**Time saved:** ~2.5 hours per new client, mostly from not re-reading my own messy notes.

## Agent 2: The Proposer

**Tool:** GPT-4o with a few-shot prompt library

I keep a folder of 12 past proposals that won. The proposer takes the scoper's output and drafts a proposal in my voice, pulling structure and pricing language from those winners. I review, adjust numbers, send.

The key detail: I force it to include a "what's NOT included" section. Clients rarely read scope-of-work paragraphs, but they read exclusions. This alone cut my scope disputes in half.

**Time saved:** ~3 hours per proposal. I used to spend 4-5 hours agonizing over pricing.

## Agent 3: The Reviewer

**Tool:** Claude Code in my terminal

Before I push any client-facing code, I run it through a review agent with my personal checklist baked into the prompt:

- Are there hardcoded secrets or tokens?
- Are error messages user-friendly or developer-leaky?
- Is there test coverage on the happy path at minimum?
- Does this break any contract in the API spec?

It doesn't replace real code review. It catches the dumb stuff I'd catch at 11pm with coffee number four. I still do a manual pass on anything touching auth or payments.

**Time saved:** ~1.5 hours per feature. Mostly from not context-switching back to old code.

## Agent 4: The Admin

**Tool:** A small Python script + OpenAI API + QuickBooks

This one is the least glamorous but highest ROI. Every Friday at 4pm, it:

1. Pulls my logged hours from Toggl
2. Matches them to client projects
3. Drafts invoice line items with descriptions I'd actually write
4. Sends me a Slack message to approve or edit
5. Emails the approved invoice via QuickBooks

The descriptions matter more than you'd think. "Dev work - 4.5h" gets paid slower than "Implemented OAuth flow with refresh token rotation and error handling." Specific line items reduce client questions, which reduces payment delays.

**Time saved:** ~3 hours per week. Plus invoices go out on time, which means I get paid on time.

## The Honest Limitation

Here's the trade-off nobody mentions: these agents make you faster, but they also make you lazier in ways that hurt. After three months of using the scoper, I caught myself not reading client emails fully because "the agent will catch it." It didn't catch a client changing their deployment platform mid-project. Cost me two days of rework.

The fix I landed on: every agent output gets a 5-minute human review with a checklist I keep taped to my monitor. No exceptions. The agents save me ~10 hours a week. The review discipline costs me ~2 hours. Net gain is still huge, but the gap between "agent output" and "shipped work" is where most people get burned.

## What I'd Do Differently

If I started over, I'd build the admin agent first. It's the least exciting but has the most measurable ROI — concrete money, concrete hours. The scoper and proposer are higher-value but harder to trust because their outputs are fuzzy. Admin work is deterministic: hours in, invoice out.

Start with the boring automation. Earn the trust, then expand to the creative stuff.

If you're running something similar, I'd genuinely like to know which agent type gave you the best return — drop it in the comments.
