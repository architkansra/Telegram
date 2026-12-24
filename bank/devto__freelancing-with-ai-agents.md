# Freelancing with AI agents

# I Replaced 60% of My Freelance Workflow with AI Agents — Here's the Exact Stack

I've been freelancing for four years. Roughly eighteen months ago I started handing routine work to AI agents instead of doing it myself. My billable hours went up, my hours-worked stayed flat, and my client complaints stayed at zero — but only after I got ruthless about where I let the agent touch the deliverable and where I kept my hands on it.

This is the actual setup, with numbers.

## What I Automated vs. What I Didn't

I split every project into three buckets.

**Bucket 1 — Agent does it, I review.** First drafts of blog posts, code scaffolding, test generation, SEO meta descriptions, email sequences, meeting summaries, invoice line-item descriptions. This is about 60% of my total output hours.

**Bucket 2 — Agent assists, I write.** Architecture decisions, client-facing strategy docs, pricing proposals, anything that requires knowing the client's unstated priorities. The agent drafts, I rewrite 70%+.

**Bucket 3 — Hands only.** Final client calls, contract negotiation, debugging production incidents at 2am, anything where being wrong costs more than being slow.

The mistake I made early on was letting agents into Bucket 3. I let an agent draft a revision to a client's pricing model. It was internally consistent and mathematically correct. It was also tone-deaf to the fact that this particular client had already rejected a similar structure twice. I had to eat two hours of awkward repair conversation.

## The Stack

**Claude Code** for anything in a terminal. I use it for scaffolding new projects, writing tests, refactoring. I keep a `CLAUDE.md` file in every repo with project-specific rules — "always use Tailwind, never inline styles, prefer Server Components." Without that file, output quality drops noticeably. With it, I accept roughly 80% of generated code unchanged.

**Cursor** for editing. I use it as a smart autocomplete more than a chat interface. The tab-completion is where the time savings live; the chat is where I get into trouble if I'm not careful.

**n8n** for glue. I self-host it on a $6/month VPS. Workflows: new Stripe payment → create Notion project page → send welcome email → schedule first call. Another one: client uploads file to a shared Dropbox folder → agent summarizes it → summary lands in Slack. These two workflows alone save me about four hours a week.

**A custom agent built on the Anthropic API** for content drafting. It's a Python script — about 400 lines — that takes a brief, pulls context from a vector store of my past writing, and produces a first draft. It is not magic. It is a well-prompted API call with retrieval. I spent three weeks tuning the prompt. The retrieval piece matters more than the model choice.

## Pricing

I did not lower my rates. This is important.

Clients are not paying for keystrokes. They are paying for judgment, accountability, and someone who answers the phone. My rates went *up* 15% after I had six months of agent-assisted work to show as portfolio. Faster delivery + same quality = premium positioning, not discount.

I do not tell clients which parts were agent-drafted. I tell them I use AI tools as part of my workflow, the same way I use linters and test runners. Nobody has ever asked for a line-by-line breakdown. If they did, I would provide it.

## The Honest Limitation

Agents are bad at *taste*.

They will produce something that is correct, complete, and competent. They will not produce something that is *distinctive*. Every blog post an agent drafts reads like every other blog post an agent drafted. Every code scaffold has the same shape. This is fine for 60% of my work. It is disqualifying for the other 40%.

The trade-off: I spend the time I save on Bucket 1 work doing more Bucket 2 and Bucket 3 work at higher quality. If I instead used the time to take on more Bucket 1 volume, I would be competing on price with people who are just running agents with no review. That is a race to the bottom and I will not run it.

## Numbers, If You Want Them

- Roughly 35 hours/week total work, of which ~21 are agent-assisted
- ~$8,400/month revenue at current rates
- Tool costs: ~$45/month (API usage, n8n hosting, Cursor subscription)
- Time saved vs. pre-agent baseline: ~12 hours/week, reinvested into client strategy work and one personal project

## If You're Starting

Do not build a custom agent first. Use Claude Code or Cursor for two weeks on real client work. Notice which tasks you keep correcting the same way. *Those* corrections become your prompt instructions. Then automate. The agents are only as good as the rules you write for them, and you cannot write good rules until you've felt the failure modes yourself.

Start with one workflow. n8n is overkill at first — Zapier or Make works fine for a single chain. Add complexity only when a workflow breaks in a way that costs you money.

And keep a kill switch. Every automated workflow I run has a manual override I can hit in under thirty seconds. I have used it twice. Both times it saved a client relationship.
