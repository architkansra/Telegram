# Content automation

# The Content Automation Stack I Actually Run (And Where It Breaks)

I automate roughly 60% of my content pipeline. Not because I'm lazy — because the other 40% is where the actual money is.

Let me be specific. I run a small portfolio of WordPress sites in the home-improvement and outdoor-gear niches. My automation stack has four layers: keyword intake, draft generation, on-page formatting, and publishing. Each layer saved me a different amount of time, and each one has a failure mode I've learned to live with.

## Layer 1: Keyword intake

I use a Google Sheets template I built three years ago. It pulls from three sources: Ahrefs (keywords with KD under 30), Reddit threads in relevant subreddits, and Amazon product titles (for product-focused posts). Every Monday I spend about 45 minutes reviewing the sheet and tagging each keyword with an intent label: informational, commercial, or transactional.

That 45 minutes is manual on purpose. I tried automating the tagging with a classification prompt, and it kept confusing "best" queries with "how to" queries. The error rate was around 20%, which is worse than just doing it myself.

## Layer 2: Draft generation

This is where most of my time savings live. I use a Python script that takes a keyword plus a SERP scrape (top 5 results, extracted headings and key points) and sends it to an LLM with a structured prompt. The prompt asks for:

- A title under 60 characters
- An outline with H2s and H3s
- A 1,200–1,800 word draft
- A meta description
- Three internal link suggestions

The script outputs Markdown files into a local folder. I review every single draft. Average review time is 25 minutes per post — down from about 90 minutes when I wrote from scratch. That's a 65-minute saving per post, which compounds fast across 8–12 posts a week.

The trick that made this work was constraining the prompt. My first version said "write a helpful article" and produced fluff. The current prompt specifies word count, heading structure, and a tone instruction: "write like someone who has used the product, not like a marketer." Big difference.

## Layer 3: On-page formatting

I use a small WordPress plugin I wrote (about 120 lines of PHP) that reads the Markdown files, converts them to Gutenberg blocks, and creates draft posts. It also:

- Sets the featured image from a stock photo pool I pre-licensed
- Adds the meta description to my SEO plugin
- Assigns categories and tags based on keyword intent

This layer saves maybe 10 minutes per post. Small, but it's the part that prevents me from skipping posts on busy days.

## Layer 4: Publishing

I do not automate publishing. Ever. Every post goes live only after I've read it in the WordPress preview, checked mobile rendering, and confirmed the links work. This is my last quality gate and I refuse to delegate it.

## Where it breaks

Here's the honest trade-off: automation makes it easy to publish mediocre content at scale. I've caught myself approving drafts that were "good enough" instead of "actually good." The volume pressure crept in and quality dipped for about two months before I noticed my bounce rate climbing.

My fix was a rule: no more than 3 posts per site per week, regardless of how many drafts are ready. If I have 12 drafts queued, 9 of them wait. This single constraint did more for my traffic than any tool.

## The numbers

- Time per post: ~25 minutes review + ~5 minutes publishing = 30 minutes total
- Weekly output per site: 2–3 posts
- Monthly cost: ~$45 (API calls, stock photos, tool subscriptions)
- Revenue per site: varies, but the automation pays for itself within the first month

If you're starting this, my advice is to automate layer 1's data collection first, then layer 3's formatting, and only touch layer 2 once you have a prompt you've tested on 20+ posts. Skip layer 4 entirely.

The biggest win isn't speed. It's consistency. I publish on schedule now, and that alone improved my indexing rate.
