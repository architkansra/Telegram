# AI tools for passive income

# Building a Hands-Off Content Pipeline with AI Tools

I built a content pipeline that earns affiliate revenue while I sleep. It started with a simple observation: most passive income projects fail because content creation becomes a bottleneck. I solved it by chaining a few AI tools into an unattended workflow that runs on a schedule.

## The stack I use

I rely on four categories of tools, though the specific brands can be swapped out as long as they expose an API:

1. **LLM API** for long-form drafting
2. **Text-to-speech model** for audio versions of articles
3. **Image generation API** for featured images and social cards
4. **Headless CMS** with an API for publishing and scheduling

All of these are connected by a serverless function that triggers once per week. The function pulls a topic from a spreadsheet, generates the assets, and pushes them to the CMS.

## The workflow, step by step

**Step 1: Topic selection**
I keep a spreadsheet of evergreen keywords. I only select topics with at least 1,000 monthly searches and a competition score below 0.3. Each row also has a target affiliate product attached.

**Step 2: Article generation**
A script sends the keyword to the LLM API with a prompt template I refined over dozens of tests. The output is roughly 1,200 words, structured with H2 headers, a conclusion, and a call-to-action box. I spend about 12 minutes reviewing and fact-checking before it goes live.

**Step 3: Repurposing**
The same article text is fed into:
- A text-to-speech tool to produce an MP3 version (roughly 8 minutes long)
- A secondary prompt that generates five social media hooks and one Twitter thread
- An image generation prompt for one featured image and three aspect-ratio variants

**Step 4: Publishing**
The CMS API creates the post, attaches the audio file as an embedded player, and schedules publication for Tuesday and Thursday mornings. The social hooks go into a separate queue for staggered posting over the following two weeks.

**Step 5: Monetization**
Affiliate links are inserted programmatically based on product mentions in the draft. If the article mentions a specific hosting provider or software tool, the script swaps in my tracking ID automatically.

## What the numbers look like

I run eight articles per month through this pipeline. The API costs average about $0.40 per article across text, audio, and image generation. Human review time is roughly 15 minutes per piece.

A single article typically generates between $12 and $40 in affiliate commissions over its first year, depending on the niche. The audio versions add a small but consistent bump in time-on-page, which helps with search rankings. After six months, a library of 48 articles usually produces enough recurring commission to cover the serverless and API costs with margin left over.

## The honest limitation

This system is passive only after the front-loaded work. The prompt templates, API error handling, and CMS integration took me about three weekends to build and debug. If an API changes its response format or the CMS deprecates an endpoint, the pipeline breaks until I fix it. It is not set-and-forget forever; it is set-and-maintain occasionally.

## Why this works

Passive income from AI comes from removing the per-unit cost of content creation. Once the marginal cost of publishing an article drops below a dollar, you can afford to target low-volume, high-intent keywords that larger sites ignore. The compounding effect of a library built this way is the real return, not any single post.
