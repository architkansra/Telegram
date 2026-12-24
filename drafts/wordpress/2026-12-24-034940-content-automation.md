# Content automation

# Content Automation: What Actually Works After Two Years of Running It

I started automating content because I was spending four hours a day moving drafts between tools. Two years later, I have a pipeline that runs without me touching most of it, and a few mistakes I want to spare you.

Here is the system I actually use, the trade-offs I have accepted, and where I draw the line.

## The Pipeline I Run

Every piece of content I publish goes through the same five stages: idea, brief, draft, edit, publish. Automation touches three of them.

**Idea capture.** I keep a Notion database with a single tag field: "idea." When I find a topic worth covering, I drop in a one-line prompt and a source link. No more. I used to write detailed outlines at this stage and it killed the habit.

**Drafting.** I use a templated prompt that I paste into Claude with the idea and one or two source links. The prompt specifies voice rules: short sentences, no hedging, one concrete example per section, a named limitation at the end. Output is 600 to 900 words. I read every word. I rewrite the intro and the conclusion myself. The middle usually survives with edits.

**Publishing.** A Make scenario takes the approved markdown from Notion, converts it to WordPress blocks, sets a featured image from a Unsplash search on a fixed query string, and schedules it. I approve before it goes live. Always.

Total active time per post: about 35 minutes. Down from four hours.

## The Tools and the Costs

- Notion: $10 per month for the team plan I already had
- Make: $9 per month on the Core plan, enough for my volume
- Claude: $20 per month
- WordPress hosting: already paid
- Unsplash: free

Roughly $39 per month in marginal cost. The pipeline produces eight to ten posts per month. That works out to about $4 per post in tooling, before my time.

## What I Tried and Abandoned

**Full auto-publish with no review.** I did this for three weeks. Two posts went out with hallucinated statistics. One cited a study that does not exist. I now review every post before it schedules. Non-negotiable.

**AI-generated featured images.** I tested Midjourney for a month. The images looked fine in isolation and inconsistent as a set. I switched back to Unsplash with a fixed search query per category. Less exciting, more coherent.

**Automated social repurposing.** I built a scenario that turned each post into five tweets. Engagement was fine. The problem: the tweets started sounding like the posts, and the posts started sounding like the tweets. Voice collapse. I now write social manually, using the post as a reference.

## The Honest Limitation

Automation makes me faster but it also makes me repetitive. The templated prompt produces structurally similar posts: hook, three sections, limitation, close. Readers have not complained, but I notice it. Every tenth post I write entirely by hand to break the pattern. It takes longer and it reads differently, and that difference is the point.

## Where to Start

If you are building this from scratch, do not build the whole pipeline. Automate one stage. I recommend starting with idea capture: a single Notion database with a tag. That alone will recover more time than any AI drafting tool, because the bottleneck for most creators is not writing, it is forgetting ideas.

Add drafting automation only after your idea system is reliable. Add publishing automation only after your drafting process is consistent. Each layer depends on the one below it being stable.

That is the whole system. Nothing here requires a team, a budget, or a subscription beyond the ones I listed. It does require the discipline to review before publish, which is the step most people skip and the one that matters most.

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)