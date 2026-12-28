# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I run three chained agent pipelines that handle topic research, article drafting, and affiliate link insertion for my niche sites. The setup costs roughly $42 per month in API fees and hosting, and it moves content from keyword to published post without me writing a single sentence.

Here is how I built it, what tools I use, and where it breaks.

## What an agent pipeline means here

An agent pipeline is a sequence of autonomous steps where the output of one agent becomes the input for the next. I do not use one general assistant. I use specialized agents, each with one job:

1. **Intake agent** pulls a keyword list from a spreadsheet and checks search difficulty against a local database.
2. **Research agent** scrapes the top five search results, extracts headings and frequently asked questions, and saves citations.
3. **Drafting agent** writes a 1,200-word article using the research notes, inserts my affiliate links in predefined spots, and formats the output as HTML.
4. **Review agent** reads the draft for broken links, keyword stuffing, and factual claims that need a source.

If the review agent flags an issue, the draft returns to the drafting agent for a rewrite. If it passes, the pipeline pushes the post to WordPress via the REST API.

## The stack I actually use

- **Orchestration:** n8n self-hosted on a $6 VPS. It triggers the pipeline on a schedule and passes JSON between agents.
- **LLM access:** OpenAI API through a paid account. I set a hard monthly cap of $50 so a runaway loop cannot surprise me.
- **Vector storage:** Weaviate, running in Docker on the same VPS. It stores past high-performing articles so the drafting agent can match tone and structure.
- **CMS:** WordPress with the REST API enabled. I create posts as "draft" status so I can do a final manual look before publishing.
- **Spreadsheet:** Google Sheets as the input queue. I drop keywords in column A, and the intake agent reads new rows.

## Step-by-step build

**Step 1: Set up the input queue.**  
Create a Google Sheet with three columns: keyword, target word count, and status. Share it with the service account your n8n instance uses.

**Step 2: Build the intake agent.**  
In n8n, add a "Google Sheets: Get All Rows" node. Filter for rows where status is empty. Pass the keyword to an HTTP request node that calls your keyword difficulty API. Save the difficulty score back to the sheet.

**Step 3: Build the research agent.**  
Use a Python code node in n8n to query a search API (I use Serper) for the keyword. Scrape the top results with Cheerio or BeautifulSoup. Extract H2/H3 headings and the "People also ask" section. Save this as a JSON blob in Weaviate with the keyword as the metadata key.

**Step 4: Build the drafting agent.**  
Prompt the LLM with a system message that defines your site voice, word count, and affiliate link rules. Feed it the research JSON from Weaviate. Ask for HTML output with specific classes for your theme. Set temperature to 0.7 so the writing stays consistent but not robotic.

**Step 5: Build the review agent.**  
Pass the HTML draft to a second LLM call with a checklist: no more than two affiliate links per 1,000 words, every health claim needs a citation, all external links open in a new tab. If the review fails, loop back to the drafting agent with the error notes. Limit the loop to three attempts so you do not burn tokens on a bad
