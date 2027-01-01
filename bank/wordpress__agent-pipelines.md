# Agent pipelines

# Building a Three-Agent Pipeline for Automated Outreach

The first pipeline I built cost me $12 in API credits and booked zero calls. It had four steps, two language models, and zero validation between them. The research agent pulled outdated details, the copy agent wrote emails that sounded like spam, and the delivery agent sent them anyway. I learned that an agent pipeline is only as strong as its weakest gate.

An agent pipeline is a sequence where the output of one autonomous step becomes the input for the next. Instead of one prompt trying to do everything, you split the work: one agent researches, one drafts, one reviews, and one executes. Each step runs in isolation, passes structured data forward, and can kill the run before money is wasted.

Here is the pipeline I run now, the tools I use, and the numbers behind it.

## The Stack

- **Orchestration:** n8n (self-hosted)
- **Research agent:** GPT-4o-mini with a web-scraping tool
- **Copy agent:** Claude 3 Haiku
- **Compliance agent:** GPT-3.5-turbo acting as a classifier
- **Delivery/logging:** Google Sheets and SendGrid
- **Validation:** A short Python script in an n8n code node

Total cost per completed run: about $0.05 to $0.07. Average execution time: 38 seconds.

## The Five Steps

**Step 1: Lead intake.** A new row appears in a Google Sheet. n8n triggers on the row and passes the lead’s name, company domain, and role into the pipeline. If any of those three fields are blank, the run stops immediately.

**Step 2: Research agent.** The agent receives the company domain, scrapes the homepage and pricing page, and returns a JSON object with three fields: `industry`, `likely_pain_point`, and `recent_change`. It is prompted to output only JSON and to mark `recent_change` as `null` if it cannot verify anything specific.

**Step 3: Copy agent.** The draft agent receives the JSON from step 2 plus the lead’s role. It writes a cold email under 120 words, three short paragraphs, no buzzwords, and one specific question tied to `likely_pain_point`. If `recent_change` is not null, it must reference it in the first sentence.

**Step 4: Compliance agent.** A classifier reads the draft and scores it from 1 to 10 on spam risk and personalization quality. If the score is below 8, the run is routed to a “needs review” tab in Google Sheets instead of being sent. If it passes, it moves to delivery.

**Step 5: Delivery.** The approved email is queued in SendGrid with a tracking pixel. The lead row in Google Sheets is updated with status `sent`, `queued_for_review`, or `rejected`, plus a timestamp of when the pipeline finished.

## One Honest Limitation

The pipeline breaks when lead data is thin. If the research agent returns `null` for `likely_pain_point`, the copy agent tends to hallucinate a problem and write something generic. I added a validation gate that rejects about 20 percent of leads before the copy step, which saves API money but means I manually follow up on a fifth of my list. The trade-off is fewer sends, but higher quality per send.

## How to Start

Pick one repetitive task in your workflow that already has clear inputs and outputs. Build a two-agent version first: one agent prepares the data, one agent produces the final artifact. Add a human review step between them before you automate delivery. Once that runs cleanly for a month, add the third agent and remove the manual gate.

Agent pipelines work
