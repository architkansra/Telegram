# Content automation

# How I Automate Content on WordPress

I run content automation across three WordPress sites. The system publishes about 16 posts per month, and I spend roughly four hours per week on maintenance and review. It is not a set-it-and-forget-it machine, but it does handle the repetitive parts of publishing so I can focus on editing and strategy.

## The stack I use

I keep the toolset small. Adding more services means more break points.

- **Airtable:** I use one base as the content database. Each record holds a topic, target keyword, outline notes, status, and the final draft.
- **Make:** This is the automation layer. It watches Airtable for status changes, sends prompts to an AI writing API, receives the draft, and pushes it to WordPress.
- **WordPress:** I publish through the REST API so posts land as drafts, not live articles. I never let automation publish directly to the public.
- **Grammarly:** I run every automated draft through this before I read it myself. It catches the obvious grammar and style slips.
- **Google Sheets:** I keep a simple log of published URLs, publish dates, and primary keywords so I can spot patterns later.

## The workflow step by step

1. **Capture the idea.** I add a row to Airtable with a working title, target keyword, and a short brief. I set the status to "Queued."
2. **Trigger the draft.** When I change the status to "Generate Draft," Make pulls the row data and sends a prompt to the AI writing API. The prompt asks for a 1,000- to 1,500-word article with H2 headings, an introduction, and a conclusion.
3. **Review the raw output.** The API returns text. I paste it into Grammarly first, then read it myself. I look for factual claims that need verification and for any phrasing that sounds generic.
4. **Edit and format.** I rewrite the introduction if it feels flat, add internal links to older posts on the same site, and insert at least one image from my media library. I set the featured image, category, and tags manually.
5. **Schedule or publish.** I change the Airtable status to "Ready," and Make pushes the post to WordPress as a draft. I log into WordPress, give it a final read, and hit Publish or schedule it for the following week.

## Numbers I track

- **16 posts per month** across the three sites.
- **1,000 to 1,500 words** per automated draft.
- **15 to 20 minutes** of human editing per post.
- **4 hours per week** total system maintenance.
- **Zero posts** published without a human reading them first.

## The honest limitation

Automation is strong at structure, volume, and keyword targeting, but it is weak at original insight. If a topic requires a personal story, a strong opinion, or firsthand reporting, I write it manually. The system works best for explanatory content, listicles, and product roundups—not for thought leadership.

## Why this matters

Content automation frees up time, but it does not remove the need for judgment. I use it to handle the first draft and the technical publishing steps, while I keep the editing, linking, and final approval in my own hands. That balance keeps the output consistent without making it feel robotic.
