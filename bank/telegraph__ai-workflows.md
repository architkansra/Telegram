# AI workflows

# The AI Workflow I Use to Automate Online Earnings

I used to copy-paste between five browser tabs every morning before I made my first dollar. Now a single automation handles intake, drafting, and delivery while I do something else. I built it with off-the-shelf tools, and it has run for months without me touching it.

## The stack

I use four main pieces:

- **n8n** for workflow orchestration (self-hosted on a $10 VPS)
- **OpenAI API** for text generation and classification
- **Google Sheets** as the lightweight database
- **Gmail** for outbound messages

Total monthly cost is roughly $40 including server fees and API usage. I process about 40 inbound inquiries per week through this system.

## The workflow, step by step

**Step 1: Capture.** A visitor fills out a Typeform on my site. The submission triggers an n8n webhook. I capture name, email, budget range, and project type.

**Step 2: Classify.** n8n sends the project type and budget to the OpenAI API with a strict system prompt: classify the lead as high, medium, or low priority, and suggest a service tier. The model returns JSON. I parse it with an n8n code node.

**Step 3: Draft.** If the lead is high or medium priority, n8n calls the OpenAI API again to draft a personalized email. I feed it the lead’s details and a pricing table stored in Google Sheets. The output is a 120-word email with a Calendly link and a payment option.

**Step 4: Log and send.** n8n writes the lead and the AI draft to a Google Sheet row. It waits for my manual approval flag in the sheet. When I mark the row "approved," n8n sends the email through Gmail and moves the row to a "sent" tab.

**Step 5: Follow-up.** Seven days after the first email, n8n checks if the lead replied. If not, it sends a one-line follow-up automatically.

## Numbers that matter

- Time spent on intake per week: dropped from 6 hours to 20 minutes.
- Cost per lead processed: roughly $0.15 in API and server costs.
- Response time to new inquiries: under 90 seconds during business hours, instant overnight.

## The honest trade-off

The system is brittle. If OpenAI changes its model behavior or my prompt drifts, the emails start sounding generic or the classification breaks. I spend one morning every few weeks auditing logs and rewriting prompts rather than earning. Automation saves time, but it trades that time for maintenance work.

## How I keep it running

I review the Google Sheet once a day to approve drafts. I never let the AI send without my sign-off because a pricing error costs more than the time I save. I also keep a manual Typeform-to-email fallback in case n8n goes down.

If you want to replicate this, start with one trigger and one AI action. Do not try to automate the entire business on day one. Build the piece that costs you the most repetitive hours, prove it works for thirty days, then add the next step.
