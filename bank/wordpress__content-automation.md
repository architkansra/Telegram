# Content automation

# Content Automation: The Workflow That Actually Stopped My Burnout

I spent three years publishing manually before I admitted the obvious: I was the bottleneck in my own content engine. Every post meant research, draft, edit, format, schedule, promote—six hours minimum, often more. Automation didn't replace my judgment. It removed the repetitive parts that were quietly eating my weekends.

Here's the system I settled on after burning through four different tool stacks.

## What I Actually Automate (and What I Don't)

The rule I follow: automate movement, never voice. Anything that moves information between places gets automated. Anything that requires an opinion stays human.

Automated:
- RSS-to-draft pipelines for news aggregation
- Social post scheduling from published URLs
- Image resizing and alt-text generation
- Internal link suggestions based on tag overlap
- Weekly content performance reports to a Slack channel

Never automated:
- Headlines (I've never seen a machine write one I'd keep)
- Intros and outros
- Anything opinionated
- Final publish button (I always review)

## The Stack I Landed On

After testing roughly a dozen tools, this is what survived:

- **Make (formerly Integromat)** for orchestration. I prefer it over Zapier for content workflows because the visual branching handles conditional logic better when a post needs different treatment based on category.
- **WordPress REST API** as the destination. Every automation ends here, never starts here.
- **Airtable** as the content calendar and single source of truth. One base, six views, zero spreadsheets.
- **Buffer** for social distribution. I tried Hootsuite and later swapped; Buffer's queue simplicity won.
- **ChatGPT via API** for first-pass drafts of structured content only—listicles, glossary entries, FAQ sections.

Total monthly cost for this stack runs about $60. That's less than one freelance article.

## The Workflow in Steps

1. **Idea capture.** Every idea goes into an Airtable form. Five fields only: title idea, category, target keyword, priority (1-3), notes. Takes 30 seconds. If it takes longer, I'm overthinking.

2. **Draft generation.** For structured formats only, a Make scenario pulls the Airtable record, sends a prompt to the OpenAI API, and writes the draft into a WordPress post as a draft (status: draft, never publish). The prompt includes my style guide as a system message. This saves me roughly 45 minutes per structured post.

3. **Human pass.** I read every draft. I rewrite the intro, tighten the conclusion, fix any claim I wouldn't defend. This is 20-30 minutes of actual thinking, which is the part that matters.

4. **Formatting automation.** A separate Make scenario triggers on status change to "ready." It checks for missing alt text, generates social preview images at 1200x630, and schedules three Buffer posts for the next 72 hours.

5. **Reporting.** Every Monday, a scenario pulls the previous week's WordPress analytics via a custom endpoint and posts a summary to Slack: top 3 posts by traffic, total sessions, and one recommendation based on which categories outperformed.

## The Numbers That Justify It

Before automation: 6 posts per month, ~36 hours invested. After: 14 posts per month, ~22 hours invested. That's not 10x. Anyone promising 10x is selling something. But a 2.3x output increase with 39% less time is real, repeatable, and sustainable. The first automation I built paid for itself in week one.

## The Honest Limitation

Here's the trade-off nobody mentions: automation multiplies whatever you feed it. If your inputs are mediocre, you'll produce mediocre content faster and more consistently than ever. I had to spend two months improving my prompts and style guide before the drafts were good enough to edit rather than rewrite. The system is only as good as the constraints you give it. Automate a bad process and you get a bad process at scale.

## Where to Start If You're New

Don't build the whole thing. Pick one painful step. For most people that's scheduling. Set up Buffer or native WordPress scheduling for two weeks before touching anything else. Once that feels boring, add the next piece. The goal is a system you forget you have, not one you manage daily.
