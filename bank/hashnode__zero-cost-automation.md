# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without a Monthly Bill

I used to spend Friday afternoons copying rows from a web form into a spreadsheet, then emailing the same three people to tell them the sheet was updated. It took forty minutes every time, and I always forgot at least one person. I replaced that whole loop with a workflow that costs nothing to run, and it has been handling the same task without my intervention for months.

Zero-cost automation means using tools with no subscription fee and infrastructure you already own or can run for free. It is not about finding a "lifetime deal" that expires in six months. It is about building on open-source software, generous permanent free tiers, and hardware that is already sitting in a drawer.

## The stack I actually use

I run everything on an old laptop that collects dust under a desk. It runs Ubuntu, Docker, and nothing else. Because the machine is already paid for, the electricity cost is the only ongoing expense, and it is negligible.

Here are the specific pieces:

- **n8n** (self-hosted via Docker): a visual workflow builder. I run it with `docker-compose` on port 5678. No cloud subscription, no per-execution fee.
- **GitHub Actions**: 2,000 free minutes per month. I use it to run Python scripts on a schedule so I do not have to keep a cron job alive on my own machine.
- **Google Apps Script**: free, tied to a Google account. I use it as a lightweight database and API endpoint when I need a spreadsheet to act as the backend.
- **Telegram Bot API**: free. I send myself notifications when a workflow finishes or fails.
- **Python 3, `curl`, `jq`**: standard tools for parsing and moving data between services.

That is the entire stack. No credit card required.

## One concrete workflow: form to spreadsheet to chat

Here is exactly how one of my automations works, step by step.

A visitor fills out a contact form on a static site. The form sends a POST request to an n8n webhook. n8n receives the JSON payload, extracts the name and email, then sends an HTTP request to a Google Apps Script web app that appends the row to a Google Sheet. Finally, n8n sends a message to my Telegram bot: "New lead: Jane Doe, jane@example.com."

The whole thing takes about two seconds. The setup took me one afternoon.

If you want to replicate it:

1. Install Docker and Docker Compose on a machine you already own.
2. Create a `docker-compose.yml` file with the n8n image, map port 5678, and add a volume for `/home/node/.n8n` so your workflows persist across restarts.
3. Run `docker compose up -d`.
4. Open `http://localhost:5678`, create a workflow, add a Webhook node, copy the webhook URL, and point your form’s `action` attribute to it.
5. Add a Function node to transform the incoming JSON into the format your Apps Script expects.
6. Add an HTTP Request node that POSTs to your Google Apps Script deployment URL.
7. Add a Telegram node using your bot token and chat ID. n8n has a built-in Telegram credential type; you only need to paste the token once.
8. Save and activate the workflow.

The n8n interface lets you see every execution. If a request fails, you can click into the run, see exactly which node returned an error, and re-run that single execution with fixed data.

## Scheduled jobs without a server

Not everything needs to run continuously. Some tasks only need to happen once a day. For those, I use GitHub Actions instead of leaving a computer on 24/7
