# AI agents

# I Let an AI Agent Handle My Lead Intake

I used to spend hours copying names, emails, and project details from my contact form into a Google Sheet. Now an AI agent does it. I connected my form to Make, which sends each submission to a language model through an API call. The agent extracts the name, email, budget, and timeline, writes the row to the sheet, and sends me a Slack message. I built the prompt with three instructions: extract contact info, flag budgets over $5,000, and draft a one-sentence reply. It handles about 20 submissions a month and costs under $2 in API fees.

The trade-off is that the agent sometimes misreads messy free-text fields, so I still scan the sheet once a week to catch errors before I reply.

If you want to try this, start with one repetitive task, pick a no-code automation tool, and write a prompt that extracts exactly three pieces of data. Do the task manually ten times before you automate it.
