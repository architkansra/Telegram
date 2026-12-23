# Content automation

# How I Automated 60% of My Content Pipeline Without Losing My Voice

When I started running a blog alongside my day job, I was spending roughly 15 hours a week on content. Writing, editing, formatting, scheduling, repurposing — it never ended. I was burning out fast and seriously considered quitting. Instead, I spent three weekends building an automation system that now handles about 60% of the mechanical work, leaving me free to focus on the parts that actually require a human brain.

Here's exactly what I built, what tools I used, and where it still falls short.

## The Problem: Most Content Work Isn't Writing

Track your time for one week. You'll likely discover that actual writing is maybe 30-40% of your effort. The rest is:

- Research and outline gathering
- Formatting in your CMS
- Scheduling social posts
- Repurposing into email, LinkedIn, or Threads
- Updating old posts with new links
- Image resizing and alt text
- Internal linking checks

That's all mechanical. Mechanical work can be automated. Creative work should stay human.

## The Stack I Actually Use

I tried Zapier, Make, and n8n. I settled on **n8n** for most workflows because it runs self-hosted on a $5/month VPS, which means no per-task pricing. For a solo creator, Make's pricing tiers become painful around 1,000 operations per month. n8n removed that ceiling.

Here's my core stack:

- **n8n** — workflow orchestration, self-hosted
- **Notion** — content database and editorial calendar
- **WordPress REST API** — direct publishing
- **Buffer** — social scheduling
- **Mailchimp** — email newsletter delivery
- **OpenAI API** — first-draft generation and repurposing
- **Canva API** — template-based image generation

Total monthly cost: roughly $47, including the VPS, OpenAI credits, and Buffer's mid-tier plan.

## Workflow 1: From Idea to First Draft

I keep a Notion database called "Ideas." Each entry has a title, a target keyword, a rough angle, and a priority tag. When I move an idea to "Approved," an n8n trigger fires.

The workflow does this:

1. Pulls the idea from Notion
2. Sends a structured prompt to the OpenAI API with my brand voice guidelines, target word count (usually 1,200-1,800 words), and a request for an outline first
3. Returns the outline to Notion as a comment for my review
4. After I approve the outline (a manual checkbox), it generates the full draft
5. The draft lands in a Google Doc shared with me for editing

The key detail: I never publish AI drafts directly. I edit every single one. The AI gives me a 70% complete skeleton. My job is to inject personal stories, verify facts, fix tone drift, and add the specifics that make content actually useful. This step alone cut my drafting time from 3 hours to about 45 minutes.

## Workflow 2: Publishing and Internal Linking

Once the edited draft is final, I move it to "Ready" in Notion. Another n8n workflow triggers:

1. Creates the WordPress post via REST API
2. Sets the category, tags, and featured image from a Canva template
3. Runs an internal link scan using a simple Python script I wrote that checks my existing posts for keyword matches and suggests 3-5 internal links
4. Adds those links to the post body
5. Sets the post to "Draft" status in WordPress — never auto-publishes

I deliberately keep the final publish as a manual click. Automated publishing has bitten me twice — once with a broken image and once with a hallucinated statistic I hadn't caught. The manual gate takes 10 seconds and has saved me from two embarrassing mistakes.

## Workflow 3: Repurposing

This is where automation shines. Once a post is live, a third workflow kicks in:

1. Pulls the published post content
2. Sends it to OpenAI with prompts for: a 250-word email newsletter version, three LinkedIn posts (each with a different angle), and a five-post Twitter/X thread
3. Creates drafts in Mailchimp and Buffer for my review
4. Schedules them across the next two weeks with staggered timing

I review and tweak each piece, but the heavy lifting of reformatting is done. This used to take me half a day per article. Now it's about 20 minutes.

## Workflow 4: Evergreen Maintenance

Every month, n8n pulls all posts older than 90 days and runs a check:

- Are there broken external links? (I use a free link checker API)
- Have I published newer posts that should be cross-linked?
- Is the meta description still under 160 characters?

It generates a maintenance report in Notion with specific action items. I spend about 30 minutes per week clearing these.

## The Numbers

Before automation: ~15 hours/week on content operations.
After automation: ~5.5 hours/week, broken down as:

- Writing and editing: 3.5 hours
- Social and email review: 1 hour
- Maintenance: 1 hour

That's a 63% reduction in time. Output increased from 2 posts per week to 4, with no drop in quality as measured by average time-on-page and email click rates.

## The Honest Limitation

Here's the trade-off nobody talks about: **automation amplifies your voice, it doesn't create one.** If your writing is generic, automated repurposing just produces more generic content faster. The AI drafts are competent but flat. They lack the specific anecdote, the contrarian opinion, the admitted mistake that makes someone trust you. Every automated piece still needs a human pass to be worth reading.

Also, the system requires maintenance. When WordPress updates its REST API, or Buffer changes an endpoint, workflows break silently. I've learned to check n8n's execution log every Monday morning. Budget about an hour per week for upkeep, or the whole thing rots.

## Where to Start If You're Building This

Don't build all four workflows at once. Start with repurposing — it's the highest-ROI, lowest-risk automation. Take your last published post, run it through ChatGPT with a prompt for social variations, and manually post them. If that feels useful, automate it. Then add publishing. Then drafting. Then maintenance.

The goal isn't to remove yourself from content. It's to remove yourself from the parts of content that a machine can do, so you can spend your limited hours on the parts only you can do.
