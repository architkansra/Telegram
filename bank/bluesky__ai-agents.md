# AI agents

# My AI Agent Runs My Invoice Follow-Ups

I gave an AI agent read-only access to my Gmail and a $50 monthly budget for API calls. Its job: find unpaid invoices older than 14 days, draft a follow-up email, and wait for my approval before sending.

Here is the setup:

1. **Trigger.** n8n watches my inbox every six hours for messages with "invoice" in the subject and no reply from me.
2. **Extraction.** The agent pulls the client name, amount due, and date from the email body and attaches it to a Google Sheet row.
3. **Drafting.** An LLM writes a three-sentence reminder using a template I approved: reference the invoice number, restate the total, and ask for a payment date.
4. **Review.** The draft lands in a "Needs Approval" label. I click a link to send or edit. Nothing goes out without my click.

In the first month, the agent drafted 42 follow-ups. I sent 38. Nine clients paid within two days of the reminder. I spent about 20 minutes total reviewing drafts instead of the four hours I used to spend scanning my inbox and writing reminders by hand.

The honest trade-off: the agent occasionally pulls the wrong invoice number when two clients email in the same thread. I still have to verify every dollar amount before approving, which means it saves time but does not remove my responsibility entirely.
