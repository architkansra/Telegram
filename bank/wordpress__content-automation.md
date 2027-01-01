# Content automation

# My Content Automation System for Niche Sites

I used to write every article by hand. That worked until I needed to publish more than four pieces a week while keeping up with client work. The bottleneck was always the blank page.

I built a content automation system that handles research, drafting, and publishing. It does not write and publish on its own without supervision, but it removes the slowest parts of production. Here is exactly how it works, what it costs, and where it falls short.

## The stack I use

I keep the tool stack small so nothing breaks when one service changes its pricing.

- **Airtable**: keyword queue and content calendar
- **Make.com**: automation glue between Airtable, the AI writer, and WordPress
- **Claude**: article drafts
- **Surfer SEO**: content briefs and optimization scoring
- **WordPress**: final publishing platform

The monthly cost runs about $78 across these tools. I treat that as a fixed production expense, not an experiment.

## The workflow, step by step

**Step 1: Batch keyword research**

I spend one block of time pulling 20 keywords at once. I look for terms with search volume above 500 and competition I can realistically rank for. Each row in Airtable gets the keyword, target word count, and primary intent. I do not add keywords one at a time as I think of them. Batching keeps the automation fed for weeks.

**Step 2: Generate briefs automatically**

When a row moves to "Ready to brief," Make.com sends the keyword to Surfer SEO and pulls back the outline structure, suggested headings, and NLP terms to include. The brief lands back in Airtable. I glance at it to make sure the outline makes sense for a human reader, then flip the status to "Drafting."

**Step 3: AI draft generation**

Make.com sends the brief to Claude with a prompt that specifies tone, word count, and formatting requirements. The model returns a first draft of roughly 1,000 to 1,400 words. I do not publish this draft. I read it once, fix any factual errors, add a personal example or two, and rewrite the introduction so it does not sound like a generic encyclopedia entry.

Editing takes me about 12 to 18 minutes per article. That is the only manual writing step left in the process.

**Step 4: Auto-publish to WordPress**

Once I mark an article as "Edited," Make.com pushes the title, body text, headings, and meta description directly to WordPress as a draft post. I log into WordPress, add a featured image, set the category, and hit schedule. From keyword to scheduled post, the active work is under 20 minutes per piece.

## What this produces

At steady state, I publish 12 to 16 articles per month across three niche sites. Before automation, I was lucky to publish six. The extra volume means more indexed pages, more long-tail traffic, and more affiliate clicks without hiring a writer.

The math works out to roughly $5 to $6 in tool costs per published article, not counting my editing time. At my freelance rate, that editing time is expensive, but it is still cheaper than paying a subject-matter expert to write from scratch.

## The honest limitation

Automation flattens voice. If every article is built from the same brief template and edited by the same person, the site starts to sound consistent but generic. Readers can tell when there is no strong opinion behind the words. I trade some personality for volume, and I have to manually rewrite the introduction and conclusion of almost every piece to keep the site from feeling like a content farm.

## Bottom line

Content automation is a force multiplier, not a replacement for judgment. The system
