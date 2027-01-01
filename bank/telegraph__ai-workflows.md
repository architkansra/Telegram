# AI workflows

# Building Evergreen AI Workflows for Online Earnings

I used to copy-paste client details from a web form into a spreadsheet, draft a custom email, and log the response by hand. Each lead took about twenty minutes. Now an AI workflow handles the intake, research, and first draft while I review the output in under two minutes.

Here is the exact setup I run.

## The Trigger

Every new inquiry hits a Tally form connected to Make.com. The form captures name, website, budget, and a short description of the project. Make watches for new submissions and passes the payload to the next module. I chose Tally because it is free for unlimited submissions and sends clean JSON to Make without custom code.

## The AI Research Step

Make sends the website URL to the OpenAI API with this instruction:

> Visit the company website and summarize what they do, who their ideal customer is, and one specific gap I can help them fix. Keep it under eighty words. Return plain text only.

I use the gpt-4o-mini model because it costs roughly $0.15 per million input tokens and $0.60 per million output tokens. At my volume, the entire research step costs less than two dollars per month. The model returns a short summary that I inject back into the Make scenario.

## The Drafting Step

A second OpenAI call turns the form data and website summary into a cold email. The prompt includes my pricing tiers and a hard rule: never promise results I cannot control. The output lands in a Google Sheet row alongside the lead's name, email, and website.

## The Routing Logic

I added a filter in Make. If the AI confidence score is above 0.8 and the budget field is not empty, the draft moves to Gmail as a scheduled send. If either condition fails, the row is flagged in Airtable for manual review. About one in five leads lands in the manual queue. I open Airtable once a day, read the flagged row, and either edit the draft or reject the lead.

## The Tracking Sheet

The Google Sheet logs every run:
- Timestamp
- Lead name
- Website
- API cost for that run
- Email status (sent, queued, rejected)
- Reply received (yes/no)

I check the sheet weekly to see which website summaries generate replies and which get ignored. If a certain industry stops responding, I tweak the research prompt and redeploy the scenario.

## Numbers From My Setup

- Leads processed per month: roughly 150
- Monthly API cost: under $5
- Time spent per lead: under two minutes, down from twenty
- Reply rate: about 12 percent
- Conversion to paid discovery call: roughly 4 percent

## The Honest Trade-Off

The workflow saves hours, but it is not hands-off. When a lead form changes a field name or the AI model updates its output format, the Make scenario breaks and leads pile up unprocessed. I spend about thirty minutes each month fixing connections and rewriting prompts. Automation removes the repetitive work, but it trades it for occasional maintenance.

## How to Start Your Own

1. Pick one repeating task in your earning system—intake, follow-up, or content repurposing.
2. Connect a form tool to Make.com or Zapier.
3. Add one AI module to research or draft based on the form input.
4. Route approved drafts to your email or CRM; send exceptions to a spreadsheet for review.
5. Log every run in a sheet so you can see what is actually working.

Start with a single scenario. Once it runs cleanly for thirty days, add the next one.
