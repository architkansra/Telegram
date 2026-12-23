# Content automation

# How I Cut Blog Production Time by 70% With a Content Automation Pipeline That Actually Works

I used to spend six hours on a single post. Research, outline, draft, edit, format, schedule — repeat. Three posts a week meant eighteen hours gone. Now the same output takes me five hours total. Here's the exact system.

## The Stack That Runs It

**Research & Ideation:** Ahrefs Content Explorer + AnswerThePublic (free tier). I pull 50 keyword candidates monthly, filter for KD under 30 and volume over 500, then cluster them into topic groups. Takes 45 minutes.

**Outlining:** Custom GPT prompt in OpenAI Playground (not ChatGPT — playground lets me save system prompts). My prompt includes: target word count, required H2s, internal link targets, and a "practitioner voice" instruction file I wrote from my own best posts. Generates outlines in 90 seconds each.

**Drafting:** Same GPT instance, different prompt. Feeds the outline, my voice file, and a "no fluff" instruction. Produces 1,500-word drafts in 2-3 minutes. I run three at once in separate tabs.

**Editing:** This is where I actually work. I spend 12-15 minutes per draft: fact-checking claims, swapping generic examples for specific ones from my experience, adding screenshots, fixing the inevitable hallucinated statistics. Grammarly Premium catches the rest.

**Formatting & Publishing:** Wordable pushes Google Docs to WordPress with formatting intact. Custom fields auto-populate: meta description, schema, featured image alt text. Two clicks per post.

## The Numbers

| Phase | Before | After |
|-------|--------|-------|
| Research/ideation (monthly) | 4 hrs | 45 min |
| Outlining (per post) | 30 min | 90 sec |
| Drafting (per post) | 3 hrs | 3 min |
| Editing (per post) | 90 min | 15 min |
| Formatting/publishing (per post) | 20 min | 2 min |
| **Total per post** | **~6 hrs** | **~1.5 hrs** |

Three posts a week: 18 hours → 4.5 hours. The other 30 minutes is weekly pipeline maintenance.

## The Prompt That Made It Work

My system prompt is 347 words. Key sections:

> You are a practitioner who has built and sold two niche sites. Write like you're explaining to a peer over coffee. No "in today's world" or "delve into." Use specific numbers from your experience. Every claim must be verifiable or labeled as opinion. Include one genuine drawback or failure per post.

The voice file is 12 posts I wrote manually — about 18,000 words — pasted into the system prompt as examples. Cost: $0.02 per 1,000 tokens. A full post draft costs roughly $0.18 in API calls.

## Where It Breaks

**Technical tutorials.** I tried automating a "set up Cloudflare Workers" guide. The draft hallucinated deprecated API endpoints and missed three critical steps I only knew because I'd broken production twice. Spent 40 minutes fixing it — longer than writing from scratch.

Now I flag technical how-tos for manual writing. The pipeline handles: comparisons, strategy breakdowns, case studies, "what I wish I knew" posts. Anything requiring live environment verification stays human.

## The Maintenance Reality

Once a month: update the voice file with my two best new manual posts. Refresh the keyword cluster list. Check API usage costs (usually $12-18/month). Update the GPT prompt when I notice a pattern — last month I added "never use 'unlock' or 'unleash'" after catching it in three drafts.

## What I'd Tell My Past Self

Don't start with the tools. Start with three manually written posts that sound exactly like you. Use those as your voice file. Build the prompt around your actual quirks — not "conversational tone" but "uses 'here's the thing' transitions and ends sections with one-sentence takeaways."

The automation amplifies your voice. It doesn't create one.
