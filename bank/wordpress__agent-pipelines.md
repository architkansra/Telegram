# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I used to run one AI agent to write articles and publish them to WordPress. It worked until it didn't. The agent would pick a keyword, draft a post, and push it live. The problem was quality control: affiliate links went to dead products, headlines were generic, and the site picked up thin content flags. I rebuilt the workflow as a pipeline—four or five agents that pass work to each other like stations on an assembly line. Each agent does one job, and none of them publish without the previous agent signing off.

## What an Agent Pipeline Looks Like

A pipeline chains specialized agents together instead of asking one model to handle everything. In my setup, the flow runs like this:

1. **Research agent** takes a keyword and pulls five source URLs.
2. **Outline agent** turns those sources into an H2/H3 structure with a word count target.
3. **Drafting agent** writes each section separately, following tone and length rules.
4. **Editor agent** checks for broken affiliate placeholders, readability, and disclosure text.
5. **Publisher agent** posts to WordPress through the REST API and assigns categories.

If the editor agent flags an issue, the draft loops back to the drafting agent. Nothing goes live without passing every station.

## The Stack I Use

I run this on a small VPS with Python. The core pieces are:

- **n8n** for orchestrating the handoffs between agents
- **OpenAI API** (GPT-4o-mini for drafting, GPT-3.5-turbo for simple classification)
- **Serper.dev** for search results in the research step
- **WordPress REST API** for publishing and updating posts
- **JSON** for the payload that moves between agents

A typical run costs me about $0.06 to $0.12 in API fees per article, depending on length. The whole pipeline finishes in roughly three to five minutes from keyword to published draft.

## Step-by-Step Build

### Step 1: Set the trigger
I start with a Google Sheet that contains one column of target keywords. n8n watches that sheet and starts the pipeline when a new row appears. You can also trigger it from a product feed if you are running affiliate content around physical items.

### Step 2: Build the research agent
The research agent receives the keyword, queries Serper.dev, and returns the top five URLs with titles and snippets. I save those into a JSON object that gets passed to the next agent. I limit it to five sources so the context window stays tight and the cost stays low.

### Step 3: Build the outline agent
The outline agent reads the research JSON and produces:
- A headline under 60 characters
- Five to seven H2 headings
- A target word count (usually 1,200 to 1,800 words)
- Notes on which sections need affiliate links

I prompt it to avoid clickbait phrasing and to match the structure of the top-ranking pages it found in research.

### Step 4: Build the drafting agent
This is the most expensive step. I split the outline into sections and call the drafting agent once per section. It writes 200 to 300 words per call, inserts `[AFFILIATE_LINK]` placeholders where the editor will fill them later, and keeps a consistent voice. I found that asking for one full article in a single prompt produces repetitive, lower-quality output.

### Step 5: Build the editor agent
The editor agent receives the full draft and checks:
- Affiliate disclosure appears within the first 150 words
- No more than three affiliate links per 1,000 words
- Readability at roughly an eighth-grade level
-
