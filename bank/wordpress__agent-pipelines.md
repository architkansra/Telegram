# Agent pipelines

# Building Agent Pipelines That Run My Online Earning System

I used to write every outreach email, research every niche, and format every landing page by hand. It worked, but it did not scale. I moved that work into agent pipelines—chained LLM calls with tools between them—and now the system handles the repetitive production while I handle strategy and exceptions.

## What an agent pipeline is

An agent pipeline is a sequence where one autonomous agent passes structured output to the next. Each agent has a role, a toolset, and a success condition. Unlike a single prompt, a pipeline splits a complex job into verifiable steps. If step three fails, the pipeline stops instead of publishing garbage.

## My stack

- **n8n** for orchestration (self-hosted on a $10 VPS)
- **OpenAI API** (GPT-4o mini for classification and routing, GPT-4 for drafting)
- **Serper.dev** for search results
- **Google Sheets** as the database and queue
- **SMTP2go** for email delivery

Monthly cost sits around $40 to $60 depending on volume, not including the VPS.

## A concrete pipeline: affiliate content factory

I run a pipeline that turns a keyword into a publish-ready affiliate article.

**Step 1: Intake agent.**  
Reads a keyword list from Google Sheets. Output: five long-tail keywords with intent tags (informational, commercial, transactional).

**Step 2: Research agent.**  
Uses Serper.dev to pull the top five search results for each keyword, extracts H2 and H3 headings, and identifies angles the competitors missed. Output: a content brief with eight headings and three gap opportunities.

**Step 3: Draft agent.**  
Writes a 1,200-word article following the brief, inserts affiliate link placeholders, and places an FTC-style disclosure in the first paragraph. Output: markdown draft.

**Step 4: Review agent.**  
Checks for broken link formats, keyword density (target range 1 to 2 percent), and readability (target grade 8). Output: pass or fail plus specific notes.

**Step 5: Publish agent.**  
If review passes, pushes the markdown to WordPress via API, sets the category, and schedules the post. If it fails, sends the draft and notes back to Google Sheets for manual revision.

The full pipeline takes about four minutes per article. Doing the same work manually took me roughly ninety minutes.

## How I set up my first pipeline

1. Pick one repeatable task that takes more than thirty minutes per instance.
2. Write down the exact steps you take, including where you copy-paste between tools.
3. Replace each manual step with an agent node. Give each node one job only.
4. Pass data between nodes as JSON, not free text, so the next agent knows exactly what to expect.
5. Add a hard stop: a review node that can kill the pipeline before anything reaches the public.
6. Run it on ten test cases before connecting it to live traffic or spending.

## One honest limitation

Agent pipelines are brittle when the underlying tools change their output format. If Serper.dev changes its JSON structure or WordPress updates its API, the pipeline breaks silently until I notice and fix the node. I check the logs once a week, and I keep a manual fallback process for every automated path so a broken node never stops income completely.
