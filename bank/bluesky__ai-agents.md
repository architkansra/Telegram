# AI agents

# The Agent I Built That Actually Saves Me 6 Hours a Week

I spent three weeks last winter building a small AI agent that monitors my inbox, drafts replies to routine client emails, and schedules them for my review. It is not fancy. It is a Python script using the Anthropic API, a few hundred lines, running on a $5/month VPS. But it saves me roughly six hours a week, and I have not touched the code in two months.

Here is what it actually does, step by step.

First, it pulls unread emails via IMAP every fifteen minutes. It filters out anything from known contacts that look like invoices or contracts, because those go to a human. For everything else, it sends the email body to Claude with a system prompt that includes my tone guidelines, my standard pricing answers, and three examples of good replies I wrote by hand. The model returns a draft. The script then creates a draft in my Gmail drafts folder and sends me a Slack ping with a one-line summary.

I review drafts in batches, twice a day. I approve about seventy percent as-is. Twenty percent need a small edit. Ten percent I throw away and write fresh. That ratio has held steady for eight weeks.

The tools I used: Python 3.11, the `anthropic` SDK, `imaplib`, the Gmail API for drafts, and a Slack webhook. Total cost is about $12/month in API calls plus the VPS. Setup took roughly forty hours including prompt tuning and edge cases like forwarded emails and thread context.

The honest limitation: the agent is terrible at anything requiring judgment across multiple emails. If a client thread spans five messages with changing scope, the draft is often wrong. It only works well on isolated, self-contained questions. I tried adding thread context and accuracy dropped, not improved, because the prompt got too long and the model started hallucinating prior commitments. So I kept it narrow. Narrow agents ship. Ambitious ones collect dust.

If you build one, start with the boring task you do every single day, not the impressive one you imagine. Measure hours saved weekly. If it is under three, the maintenance is not worth it.
