# AI agents

# I built an AI agent that handles my invoices

I run a LangGraph agent tied to my inbox and accounting software. It scans for new invoices, pulls the vendor name, total, and due date, then drafts a payment queue for my review. I capped autonomous spending at $500; anything above that stops for manual approval. In one month it touched 14 invoices and cut my data-entry time by roughly three hours.

The stack is simple: Python, OpenAI API, IMAP read-only access, and a PostgreSQL table that logs every processed thread so nothing gets handled twice.

The honest trade-off is accuracy: it occasionally misreads a line item or misclassifies a tax rate, so I still eyeball every draft before I click send. It works as a copilot, not an autopilot.
