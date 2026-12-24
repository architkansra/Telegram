# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run Workflows for $0

I used to pay $29 a month for a workflow tool that sent me three emails a day. I cancelled it after realizing the same logic fit into a 40-line Python script and a cron job. Since then, I have run every personal automation I need without a subscription.

Here is the stack I actually use, the exact workflow I built with it, and the trade-off no one mentions.

## The zero-cost stack

I combine local execution with free cloud minutes so I do not need a credit card anywhere.

- **n8n (self-hosted)** — A visual workflow builder I run inside Docker on an old laptop. It connects to HTTP APIs, reads files, and sends messages without a license fee. I only use it for workflows that need branching logic or visual debugging.
- **Python 3 + cron** — For scheduled scripts on Linux or macOS. On Windows, I use Task Scheduler instead. A simple script can check a website, parse a CSV, or rename files, then run on a timer.
- **GitHub
