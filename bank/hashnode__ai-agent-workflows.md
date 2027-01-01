# AI agent workflows

# How I Build AI Agent Workflows for Automated Online Earnings

I stopped writing standalone prompts and started building agent workflows when my manual outreach process hit a ceiling. A single LLM call could draft an email, but it could not find the right contact, verify the site was active, log the interaction, and follow up two weeks later without me babysitting every step. That gap is what an agent workflow closes.

## What I mean by an agent workflow

To me, an agent workflow is a chain of LLM-powered steps where each step can call external tools, make a decision based on results, and pass structured context to the next step. It is not one big prompt. It is a small team of specialized agents sharing a scratchpad.

I run mine on an automation platform (I use n8n, but Make or similar works), connected to an LLM API, a search API, a scraping tool, and a spreadsheet for state. The cost per full run is usually between $0.40 and $1.20, depending on how many pages the research agent reads.

## The workflow I use for content-driven earnings

Here is the exact five-agent pattern I use to turn a keyword list into published, monetized content.

### Agent 1: Research

Input: one keyword and one target domain.

This agent runs three search queries, opens the top three results, and extracts:
- The main topic angle
- The average word count of ranking pages
- The monetization methods visible (affiliate links, display ads, products)

It writes a brief to a Google Sheet row and flags if the domain appears abandoned (no updates in the visible archive).

### Agent 2: Outline

Input: the research brief.

This agent generates a content outline with H2 and H3 headings, a proposed title, and a list of internal linking opportunities. It does not write the article yet. It only plans.

I review the outline manually. If I reject it, the row moves to a "revision" tab and Agent 2 tries again with a tighter constraint. If I approve, it moves forward.

### Agent 3: Draft

Input: the approved outline plus the research brief.

This agent writes the full article in sections. It writes one section at a time so the context window does not collapse, then stitches them together. It inserts placeholder affiliate links where the research agent flagged relevant products.

Typical output: 1,200 to 1,800 words.

### Agent 4: Publish

Input: the drafted article.

This agent pushes the content to my CMS via API, sets the category, adds the meta description, and schedules the post. It also updates the spreadsheet row with the published URL and the date-free status flag "live."

### Agent 5: Follow-up

Input: the published URL.

Seven to fourteen days after publication (the exact gap is a variable I set), this agent checks if the page is indexed by querying the search API with the URL. If it is not indexed, it triggers a re-submission to the search console API. If it is indexed, it logs the position and moves on.

## The numbers I track

For every 100 keywords I feed into this system:

- About 70 make it past Agent 1 because the other 30 are on dead domains or overly saturated topics.
- Of the 70, I manually reject about 10 outlines at the gate.
- The remaining 60 get drafted, published, and monitored.
- My time investment drops from roughly four hours per article manually to about 12 minutes of review per article in the workflow.

The system does not replace my judgment. It replaces the copying, pasting, and formatting.

## One honest limitation

The biggest trade-off is error propagation. If Agent 1 misreads a competitor’s monetization model
