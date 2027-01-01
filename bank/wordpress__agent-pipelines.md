# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

The first agent pipeline I built cost me $47 in API fees and earned nothing. The second pipeline paid for those fees and then some.

An agent pipeline is a chain of autonomous steps where each step hands its output to the next. Unlike a single prompt that writes one article, a pipeline splits the work: one agent finds the topic, another researches it, a third drafts, a fourth edits, and a fifth publishes. I run mine to support affiliate content and digital product sales on WordPress sites.

Here is how I structure them, the tools I use, and where they break down.

## The pipeline I run

My standard pipeline has five stages. It starts with a keyword or product idea and ends with a published WordPress post that includes monetization links.

**Stage 1: Trigger**
I use n8n as the orchestration layer. A manual trigger or a scheduled watch on a Google Sheet row starts the run. The sheet contains a niche, a seed keyword, and a target affiliate program.

**Stage 2: Research agent**
The first agent calls Serper.dev to pull the top search results for the seed keyword. It extracts titles, URLs, and snippets, then summarizes what the top three pages cover and where they leave gaps. Output: a brief with three underserved angles.

**Stage 3: Writing agent**
A second agent receives the brief and drafts a 1,200- to 1,800-word post. I prompt it to write in a first-person practitioner voice, include one concrete example per section, and avoid generic introductions. It outputs raw Markdown.

**Stage 4: Review agent**
A third agent checks the draft against a rubric: no unsupported claims, at least two internal link opportunities, natural placement for one affiliate link, and a clear call to action. If it fails, it sends the draft back to the writing agent with specific notes. I allow two revision loops before it proceeds anyway.

**Stage 5: Publishing agent**
The final agent pushes the approved Markdown to WordPress via the REST API, sets the category and tags, creates a featured image placeholder, and schedules the post. It also logs the post URL and expected affiliate link in Airtable.

## Specific tools and numbers

- **Orchestration:** n8n self-hosted on a $6/month VPS.
- **LLM:** OpenAI API, gpt-4o-mini for drafting and review; costs about $0.012 to $0.03 per pipeline run depending on length.
- **Search:** Serper.dev, roughly $0.001 per search.
- **CMS:** WordPress with the REST API enabled and application passwords for authentication.
- **Tracking:** Airtable base with columns for keyword, post URL, publication date, clicks, and earnings.

A full pipeline run takes about four to seven minutes. I typically run 10 to 15 per week across three sites. At current token prices, each run costs under $0.05 in API fees, not counting the VPS and search API.

## Where I place the earning logic

The pipeline does not just publish content. Before the publishing agent fires, a separate logic block checks whether the target niche has an active affiliate program in my approved list (ShareASale, Amazon Associates, or a direct partner). If yes, the writing agent is instructed to weave in one affiliate link naturally. If no, the pipeline still publishes but flags the row in Airtable for manual review so I can decide whether to add a digital product banner instead.

I track earnings per pipeline rather than per post. One pipeline that targets a high-intent software review keyword has historically outperformed broad informational pipelines by about 3:1 in affiliate clicks, even with lower traffic.

##
