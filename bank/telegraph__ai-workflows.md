# AI workflows

# The Workflow That Cut My Client Work From Three Days to Four Hours

I run a small content studio, and for most of 2023 my bottleneck wasn't ideas or writing speed — it was the glue between tasks. Research lived in one tab, drafts in another, approvals in email, and final files in a folder nobody could find. I tried six different "productivity" setups before landing on a four-step AI workflow that I now use for roughly 80% of my projects.

Here is the exact system, with the tools named, the numbers attached, and the one place it still breaks.

## The Four Steps

**1. Brief extraction — 10 minutes, down from 90.**

Every project starts with a client call, a voice memo, or a messy email thread. I paste the transcript or thread into Claude with a fixed prompt:

> "Extract: deliverable, audience, tone, three must-haves, three must-avoid, deadline implied (not stated), and the single sentence the client would use to judge success. Output as a table. Do not draft anything yet."

The "do not draft anything yet" line matters. Without it, the model skips to writing copy, and I lose the structured brief. I save the table as a Markdown file named `brief.md` in the project folder.

**2. Research condensation — 20 minutes, down from 4 hours.**

I used to read 15–25 sources per piece. Now I run a two-pass system. First, I feed URLs into a Perplexity thread and ask for "facts, with source links, that a skeptical editor would accept." Second, I take that output and run it through Claude with: "Flag any claim that lacks a primary source. Remove it or mark it [UNVERIFIED]." On average, this cuts the research doc from 4,000 words to 900 usable ones.

**3. Drafting in passes, not in one shot — 90 minutes total.**

I do not ask for a finished article. I ask for three things in sequence:

- Pass one: an outline with section headers and one sentence per section, plus a suggested word count.
- Pass two: one section at a time, each with a target of 250–350 words.
- Pass three: a transition and conclusion pass only.

Between passes I edit by hand. The model writes faster than I read, so I read every paragraph before moving on. A full 1,500-word piece takes me about 90 minutes of active work, versus the three hours it took when I drafted linearly.

**4. Repurposing — 15 minutes.**

From the finished piece, I generate: five social posts (each under 280 characters, each making one point), one email newsletter blurb (120 words), and a short script for a voiceover (90 seconds spoken). These go into a `repurpose.md` file. I edit them, but the skeleton is done.

## The Tools and Costs

I use Claude (Pro, $20/month), Perplexity (Pro, $20/month), and Notion for storage. Total AI spend: $40/month. I tried adding Zapier for automation between steps and abandoned it — the handoffs were too contextual for reliable automation, and I lost more time debugging than I saved.

## Where It Breaks

The honest limitation: this workflow assumes the client knows what they want. When the brief is vague ("make it sound professional, like Apple"), step one produces a clean table that is confidently wrong. The model will not push back. It will give me a beautiful brief that describes an Apple ad for a product that is not an Apple product. I now add a 15-minute call before step one on any project where the client cannot name a single competitor. That call is not billable in my head, but it saves a full day of revision later.

## The Numbers, Summarized

- Time per 1,500-word article: 2.5 hours (down from ~7)
- Research sources processed: 15–25, output 900 words of usable notes
- Cost: $40/month in tooling
- Failure mode: confident, well-formatted bad briefs when the input is vague

If you adopt one piece, adopt the "do not draft anything yet" instruction. That single line is worth more than any tool subscription I have ever paid for.
