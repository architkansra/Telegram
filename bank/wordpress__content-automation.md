# Content automation

# The Content Automation Stack I Run on 4 Hours a Week

I publish a blog post, a newsletter issue, and three social variants from a single idea, and the whole loop takes me about four hours a week. The rest is plumbing. I did not get there by buying a “content robot.” I got there by writing down every step I took from idea to publish, then automating only the boring ones.

## Step 1: Map the pipeline before touching any tool

I listed 17 distinct steps from “topic idea” to “published and measured.” Nine of them were mechanical: collecting ideas, tagging them, drafting from a brief, formatting, scheduling, cross-posting, appending UTM parameters, exporting analytics, and sending a performance digest. Eight stayed human: choosing the angle, writing the hook, deciding what to cut, and anything with an opinion.

That split is the whole strategy. Automate the 9, protect the 8.

## Step 2: The stack I actually use

- **Idea bank:** a Notion database with columns for pillar, search intent, stage, and source. Every idea enters here first.
- **Draft generation:** I feed a structured brief — audience, angle, three key points, CTA — into an LLM and ask for an outline plus a rough draft. The brief is the secret; the model fills in prose, not thinking.
- **Editing:** a grammar checker for typos, then a manual read for voice. I always read aloud.
- **Scheduling:** the blog goes out through WordPress’s built-in scheduler. Social variants queue in Buffer.
- **Cross-posting:** a Make.com scenario watches the RSS feed. On new publish, it creates a newsletter draft in Mailchimp and drops three caption variants into a Google Sheet for review.
- **Analytics:** Make pulls GA4 and Search Console data into a Google Sheet weekly, then posts a short digest to a Slack channel.

Total tooling cost: about $45 a month. The hours saved are worth far more than that.

## Step 3: The brief template that makes drafts usable

The model is only as good as the input. My brief is six lines:

1. Audience and their problem
2. One sentence angle
3. Three supporting points, each with a specific example or number
4. One honest limitation or trade-off to include
5. Target length and format
6. CTA

Without line 4, the output sounds like a brochure. With it, the draft already contains the “real practitioner” texture I want, and my editing pass shrinks from an hour to about fifteen minutes.

## Step 4: The human pass I never skip

Automation handles volume; it does not handle judgment. Every post gets a fifteen-minute human edit where I check three things: does the opening sound like me, are the numbers real and sourced, and is there at least one point I would push back on. If a draft has no pushback, I rewrite until it does.

## The trade-off I live with

Speed costs nuance. Automated drafts are competent and flat. They will never produce the weird specific anecdote that makes a post memorable, and they will happily hallucinate a plausible statistic. My rule: the model writes scaffolding; I write the load-bearing walls. When I violate that rule — usually when I am tired and accept a draft as-is — the post underperforms and I can always tell which one it was.

If you try this, start with one piece of the pipeline, not all nine. Automate scheduling first. Then cross-posting. Then drafting. Each layer you add should buy back time you spend on the writing itself, not replace it.
