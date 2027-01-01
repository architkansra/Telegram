# AI workflows

# My AI Workflow for Client Intake

I used to spend Tuesday mornings copying client emails into a spreadsheet, drafting replies, and setting calendar reminders to follow up. Now I spend those mornings writing, and the system handles the intake.

Here is the exact workflow I run, the tools I use, and where it still needs me.

## The Setup

The workflow lives in Make.com. It watches a shared Google Workspace inbox for new messages. When a message arrives, the scenario checks two things: the subject line must contain words like inquiry, project, or proposal, and the sender must not already be in my Airtable base.

If both conditions pass, the scenario does the following:

1. **Extracts data** – I send the email body to a large language model via API with a prompt that pulls out the sender’s name, company, stated budget, timeline, and project type into JSON.
2. **Creates a record** – That JSON pushes a new row into Airtable with fields for status, owner, and next step.
3. **Drafts a reply** – A second LLM call writes a first-draft response using a template I saved in Notion. The draft lands in Gmail as a scheduled draft, not a sent email.
4. **Notifies me** – A Slack message drops into my channel with the Airtable link and a button to open the Gmail draft.

The whole scenario has 12 modules. It runs three or four times a day. I review and send each draft in about 90 seconds.

## What It Costs

Make.com runs the scenario on its core plan, which costs roughly $18 per month at my volume. The LLM API usage adds about $12 per month. Airtable and Slack are on free tiers for this level of use. Total: around $30 per month to remove roughly five hours of manual admin work each week.

## The Limitation

I never let the system send automatically. The language model sometimes misses nuance—a client writing “we’re not ready yet” can mean “never” or “in six months,” and the model cannot always tell the difference. The trade-off is that I trade full automation for accuracy. I still have to read every draft before it goes out.

If you build something similar, start with one trigger and one action. Add the LLM step only after the data moves reliably between apps. A broken automation costs more time than it saves.
