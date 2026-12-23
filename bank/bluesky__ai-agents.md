# AI agents

# How I Run a Simple AI Agent for Lead Sorting

I built an agent that reads my contact form submissions and decides which ones are worth a reply. It runs on a $6 VPS, uses n8n for the workflow, and calls a small language model via API to classify each message.

Here is the setup:

1. A new form submission hits a webhook.
2. n8n pulls the name, email, and message body.
3. The agent gets a system prompt: "Classify this as spam, sales, or support. Output only the label."
4. If the label is support, it creates a ticket in my help desk and emails me. If sales, it adds a row to a Google Sheet. Spam gets deleted.

I have it processing about 40 submissions a week. Each classification costs roughly $0.003 in API tokens, so the whole thing runs for under a dollar a month. It saved me roughly five hours of manual sorting.

The trade-off: the agent occasionally mislabels a nuanced message, so I still spot-check the spam folder once a day.
