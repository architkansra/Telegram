# Automation tips

# Automation Tips I Actually Use

I automate boring work by timing it first. If a task takes under three minutes and I catch myself doing it repeatedly, I write the steps down before touching any tool.

My basic stack is simple: shell scripts for file movement, cron for scheduled jobs, and n8n for connecting services that have APIs. For browser tasks, I use Playwright only when there is no API, and I keep those scripts short.

My rules:

1. Automate the deterministic part only.
2. Keep a human approval step for anything that sends money, emails, or public posts.
3. Store outputs in plain text or CSV so I can inspect them without opening a special app.
4. Add one retry with a clear error message, then stop.

One honest limitation: automation creates maintenance debt. When a website changes its layout or an API adds a field, the script can fail silently. I reduce that risk by logging every run and keeping one manual fallback path for the task.

The best automation is boring, reversible, and easy to delete.
