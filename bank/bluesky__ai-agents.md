# AI agents

# I Let an AI Agent Handle My Invoice Follow-Ups

I stopped copying and pasting between my inbox, my earnings spreadsheet, and my invoicing tool. I handed that loop to an agent.

My setup is simple: n8n watches for new emails with “invoice” in the subject line. When one arrives, the agent pulls the sender, amount, and due date, checks the row against my Google Sheet, and either logs the payment or drafts a polite follow-up in Gmail for me to approve. I review the draft, hit send, and the agent marks the row as contacted.

It processes roughly 40 messages per week. That saves me about five hours of manual admin and keeps my follow-up rate at nearly 100 percent. API costs run around $12 per month, plus the server fee for n8n.

The honest limitation: the agent cannot negotiate or interpret tone. If a client replies with a dispute, a partial payment excuse, or an emotional message, the agent flags it and leaves it in my inbox. I still handle those conversations myself.

If you want to replicate this, start with one narrow trigger, one data source, and one output. Do not try to automate your entire business at once.
