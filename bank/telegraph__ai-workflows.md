# AI workflows

# My AI Workflow for Hands-Off Online Earnings

I used to spend Sunday nights rewriting product descriptions until 2 a.m., then wonder why I had no energy left for actual strategy. I built a workflow that now handles the production side of my content sites, and it runs whether I am at my desk or not.

Here is exactly how it is put together, what it costs, and where it still needs me.

## The setup

I use four main pieces: Airtable as the database, Make as the automation glue, an LLM API for writing, and WordPress as the publishing endpoint. My monthly spend on these tools is roughly $47, not including hosting.

The workflow starts with a simple form where I drop a topic and a target keyword. That form creates a record in Airtable with these fields:

- Topic
- Primary keyword
- Target word count
- Status (Idea, Researching, Drafting, Ready, Published)
- Affiliate links to include

## Step 1: Research without rabbit holes

When I move a record to "Researching," a Make scenario fires. It sends the keyword to Perplexity through an API connection and asks for three verified source URLs, two statistics, and one counterintuitive angle most competitors miss.

The output lands back in Airtable as a notes block. I scan it for 90 seconds. If the stats look stale or the sources are thin, I kill the record and pick a different keyword. This step keeps me from publishing generic fluff.

## Step 2: Drafting with a strict system prompt

Once research is approved, I flip the status to "Drafting." That triggers another Make scenario that pulls the notes and sends them to an LLM with this system prompt:

> You write affiliate-focused product guides for readers who are ready to buy. Tone is direct and slightly skeptical. Never use the phrases "in conclusion," "it is important to note," or "in today's digital age." Include a short pros/cons table. End with a buying checklist.

The model returns a 1,200-word draft in under two minutes. I have it output directly into a Google Doc, which keeps a version history I can revert to if the AI goes off the rails.

## Step 3: My 15-minute human pass

I do not publish raw AI output. I spend about 15 minutes on each draft doing three things:

1. Verify every statistic against the source links from Step 1.
2. Insert my own affiliate links in the specific places the workflow marks with `[LINK HERE]`.
3. Rewrite the introduction so it sounds like a person talking, not a brochure.

This is the only part I cannot delegate without losing trust with readers.

## Step 4: Publish and schedule

When the draft is ready, I change the Airtable status to "Ready." A final scenario pushes the text to WordPress as a draft post, sets the category, and schedules it for the next available Tuesday or Thursday morning slot. I batch eight articles per month this way.

## The numbers

Before this workflow, one article took me about four hours from idea to publish. Now it takes me roughly 20 minutes of actual work. I publish eight articles monthly across two niche sites. Each article earns between $200 and $400 over its first six months through a mix of affiliate commissions and display ads. The workflow itself has been running for over a year without a major break.

## The honest limitation

The biggest trade-off is that the AI occasionally invents statistics or attributes a quote to the wrong source. Because of that, full automation is not an option. I still have to fact-check every number before anything goes live. If you are looking for a "set it and forget it" system that requires zero human oversight, this is not it. The time savings are
