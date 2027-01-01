# Agent pipelines

# How I Build Agent Pipelines for Automated Online Earnings

I use agent pipelines to run the repetitive parts of my online income streams. A pipeline is a sequence of autonomous agents, each responsible for one narrow task, passing structured output to the next until a job is finished. Rather than asking one prompt to research, write, and send, I split the work into stages so each agent has a clear job and a verifiable output.

## The pipeline I run for service outreach

I built a pipeline that finds local businesses, qualifies them, drafts personalized outreach, and logs the result. Here is how it is wired together.

**Tools in the stack**
- n8n (self-hosted) for orchestration
- OpenAI API (GPT-4o-mini for classification, GPT-4o for writing)
- Google Sheets as the state database
- Apify for web scraping
- SendGrid for email delivery

**The five steps**
1. **Scrape**: Apify pulls business names, websites, and review counts from a directory. Output lands in a Google Sheet with a status column set to "pending."
2. **Qualify**: Agent A reads the business homepage and decides if the company is a fit. It returns JSON with `fit` (yes/no), `estimated_budget`, and `reason`. I set a temperature of 0.2 here because I want deterministic decisions, not creativity.
3. **Personalize**: Agent B reads the "About" page and writes one specific first sentence referencing a real detail on the site. It outputs only that sentence.
4. **Assemble**: Agent C combines the first sentence with a fixed offer template, checks for spam trigger words, and assigns a send hour based on the business timezone.
5. **Send and log**: SendGrid delivers the email. n8n updates the row in Google Sheets to "sent" and records the message ID.

**Numbers I track**
- Volume: 300 prospects per week
- API cost: roughly $8 per week in tokens
- Qualification accuracy: about 85% on fit decisions; the remaining 15% go to a manual review tab
- Reply rate: roughly 4% across cold sends

## How to build your first pipeline

**Step 1: Pick one repeatable income task**
Choose something you already do manually at least once a week. Examples: finding affiliate partners, summarizing competitor pricing, turning blog posts into social threads, or qualifying inbound leads. The task must have a clear input and a clear output.

**Step 2: Map the stages**
Draw the workflow on paper before touching any tool. For example:
- Input: raw URL
- Stage 1: extract text
- Stage 2: classify intent
- Stage 3: generate response
- Stage 4: store or send

Each stage should be testable in isolation. If Agent B writes garbage, you should be able to see exactly what Agent A passed to it.

**Step 3: Set up state storage**
Use Google Sheets, Airtable, or Supabase to track every run. Columns should include input, stage outputs, status, error message, and timestamp. Without state, you cannot debug why a pipeline stalled at step three.

**Step 4: Build agents with narrow prompts**
Write system prompts that define one job, one output format, and one fallback behavior. Example for a qualification agent:
- Job: decide if the website belongs to a local service business with under 50 employees
- Output: valid JSON only, keys `fit`, `confidence`, `reason`
- Fallback: if the site is unreachable, return `fit: "unknown"` and stop

**Step 5: Connect with orchestration**
Use n8n or Make to watch your spreadsheet for new rows, pass data between API calls, and handle
