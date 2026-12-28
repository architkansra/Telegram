# Agent pipelines

# How I Build Agent Pipelines for Automated Online Earning

I started building agent pipelines after I got tired of manually copying leads from one spreadsheet to another, then writing follow-up emails by hand. An agent pipeline is a sequence of automated steps where an AI agent handles a specific task, passes its output to the next step, and moves a project forward without me touching it every time.

My pipeline runs on n8n for orchestration, connected to a language model API, a vector database for context, and Stripe for payments. I use Make.com as a backup when I need to move data between apps that don’t have native webhooks. The whole thing costs me roughly $40 to $80 per month in tool fees and API usage, depending on volume.

Here is the pipeline I use for a lead-generation and outreach offer:

**Step 1: Intake.** A prospect fills out a Typeform. The submission triggers a webhook in n8n that captures name, email, website, and budget range.

**Step 2: Qualification agent.** An LLM receives the form data and scores the lead from 1 to 10 based on budget, industry fit, and how clearly they describe their problem. If the score is below 6, the pipeline sends a polite auto-reply and stops. If it is 6 or higher, it moves forward.

**Step 3: Enrichment agent.** The pipeline pulls the prospect’s website, scans the homepage and pricing page, and summarizes what they sell and who their customers are. I store this summary in Supabase so the next agent can reference it.

**Step 4: Drafting agent.** Using the qualification score and the enrichment summary, a second LLM writes a three-sentence outreach email. It references one specific thing from the prospect’s site so it does not look like a template. The draft lands in my Gmail drafts folder, not sent automatically.

**Step 5: Human gate.** I open the draft, make one small edit if needed, and hit send. This takes me about 30 seconds per lead. I do not let the agent send unsupervised because a wrong name or a hallucinated detail costs more trust than it saves time.

**Step 6: Follow-up agent.** If there is no reply after four days, the pipeline sends a short nudge email. If there is still no reply after eight days, it moves the lead to a long-term nurture list and stops contacting them.

One honest limitation: pipelines break when APIs change or when a website updates its structure and the enrichment step scrapes the wrong element. I spend about one hour per week fixing broken steps and updating prompts. The automation saves me roughly ten hours of manual work weekly, but it is not a set-it-and-forget-it system. It is more like a machine that needs occasional oiling.

If you are building your first pipeline, start with only two steps: intake and one AI task. Add more steps only after the first two run cleanly for a month.
