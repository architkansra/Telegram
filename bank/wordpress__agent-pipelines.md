# Agent pipelines

# Building an Agent Pipeline for Automated Content Earnings

I run three niche sites that earn through affiliate links and display ads. For a long time, I published everything by hand. Then I built an agent pipeline that handles research, drafting, and publishing without me touching each post.

An agent pipeline is a chain of LLM-powered steps where the output from one agent becomes the input for the next. Unlike a single prompt that tries to do everything, each agent in the pipeline has one job: research, write, edit, or publish.

Here is the exact setup I use.

## The Stack

- **Orchestration:** n8n
- **Language model:** OpenAI GPT-4o-mini via API
- **Web search:** Serper.dev
- **Publishing:** WordPress REST API
- **Tracking:** Google Sheets
- **Image source:** Unsplash source URL

API costs run about $0.12 per finished article. The full pipeline executes in roughly 90 seconds.

## The Pipeline Steps

**Step 1: Trigger**
A new row is added to a Google Sheet with a target keyword and a site name. That row starts the n8n workflow.

**Step 2: Research agent**
The first agent receives the keyword. It searches the web, pulls the top five competing articles, extracts their headings, and identifies content gaps. It returns a structured brief with a suggested outline, target word count, and three affiliate product categories to mention.

**Step 3: Writer agent**
The writer agent takes the brief and drafts a 1,200-word article. I give it strict rules: no unsupported health claims, exactly two affiliate link placeholders per post, and a conclusion that summarizes the buyer’s decision in three bullet points.

**Step 4: Editor agent**
A second LLM agent reviews the draft for formatting errors, repeats, and broken internal-link logic. It flags anything that looks like a hallucinated statistic and returns a cleaned version.

**Step 5: Publisher agent**
The final agent pushes the cleaned draft to WordPress as a draft post via the REST API. It assigns the correct category, pulls a relevant featured image from Unsplash, and writes the post ID back to the Google Sheet.

**Step 6: Human gate**
I review every draft in WordPress before hitting publish. The pipeline writes the content; I make the final call.

## One Honest Limitation

The pipeline occasionally invents product prices or availability details. Because the writer agent does not browse live product pages in real time, I have to manually verify affiliate pricing and commission rates before publishing, or the links can send readers to outdated offers.

## What This Changed

I publish four to five articles per week across my sites using this pipeline. The time I spend on each piece dropped from about three hours to roughly twenty minutes, mostly spent on the final review. The system runs whether I am online or not, which means new content goes live on a schedule instead of whenever I find time to write.

If you are building something similar, start with two agents—research and write—before adding an editor or publisher. Adding too many steps at once makes debugging harder when an API key expires or a search result changes format.
