# Agent pipelines

# Building an Agent Pipeline for Automated Online Earnings

I run a small network of niche content sites. For two years I wrote every article by hand. Then I built an agent pipeline that handles research, drafting, and publishing while I sleep.

An agent pipeline is a chain of autonomous steps where one agent's output becomes the next agent's input. Instead of asking one AI to "write a blog post," I split the work into specialist agents. Each one has a narrow job, a strict output format, and a fallback if it fails.

Here is the exact pipeline I use, the tools I connect, and the numbers I track.

## The Stack

- **n8n**: workflow orchestration and API glue
- **OpenAI GPT-4o**: reasoning and drafting
- **Serper**: Google search results API
- **WordPress REST API**: publishing and media upload
- **Google Sheets**: job queue and status tracking
- **Airtable**: cost and performance logging

## The Pipeline Steps

**Step 1: Trigger**
A new row appears in Google Sheets with a target keyword, a niche site label, and a monetization goal (affiliate link, display ad, or lead capture). The sheet is the only manual input I touch.

**Step 2: Research Agent**
The first agent receives the keyword. It runs three to five search queries through Serper, scrapes the top five competing pages, and extracts:
- The main headings competitors use
- Questions asked in "People also ask" boxes
- Missing subtopics I can cover better

Output: a 300- to 500-word research brief saved as a text file.

**Step 3: Drafting Agent**
The second agent takes the brief and writes a 1,200- to 1,500-word article. It follows these rules:
- Use H2 and H3 tags only
- Include a "Quick Answer" box in the first 200 words
- Place one internal link suggestion per 500 words
- End with a CTA block matched to the monetization goal

Output: markdown content.

**Step 4: Editing Agent**
The third agent reviews the draft for:
- Factual claims without sources
- Repetitive phrases
- WordPress-ready HTML conversion

If its confidence score falls below 80 percent, it flags the article for my manual review. Otherwise, it converts the markdown to clean HTML.

**Step 5: Publisher**
The pipeline sends the HTML to WordPress via the REST API. It creates the post as a draft, assigns the correct category, and pulls a featured image from an Unsplash source URL based on the keyword.

**Step 6: Logger**
Every run logs to Airtable: keyword, site, tokens used, total cost, and time from trigger to draft. My average run takes 8 to 12 minutes and costs between $0.18 and $0.34 in API fees.

## What I Publish

I run this pipeline 4 to 6 times per week across three sites. Most articles need a 10-minute human pass before I hit publish—usually to add a personal example or replace a generic internal link. I never publish raw agent output directly to live.

## The Limitation

The honest trade-off is maintenance. When an API changes its response format or a search engine updates its markup, the research agent breaks and returns empty briefs. I spend roughly one hour per month fixing pipeline steps that worked fine the month before. If you are not comfortable debugging JSON payloads and API authentication, this system will cost you more time than it saves.

Start with one agent doing one job. Chain them only after each step produces consistent output on its own.
