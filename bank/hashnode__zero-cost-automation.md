# Zero-cost automation

# Zero-Cost Automation: The Stack I Run Without a Monthly Bill

I stopped paying for automation software after my monthly bill passed $40. My first automation was a 12-line Python script that moved email attachments from my inbox to a local folder. It ran on a laptop I already owned. Since then, I have replaced every paid automation service in my workflow with a combination of open-source tools, free-tier SaaS plans, and utilities already installed on my operating system. Zero dollars per month does not mean zero effort, but it does mean the only recurring cost is electricity and my own time.

## The ground rules

I treat “zero cost” as zero recurring cash outflow. If I already own the hardware, using it does not add a line item to my budget. I avoid tools that require a credit card to start, even if they offer a trial. My stack must work on Linux, macOS, or Windows without me buying a dedicated server.

The tools I actually use:

- **n8n** – self-hosted via Docker. Visual workflow builder with hundreds of nodes. No per-task fee when you run it yourself.
- **GitHub Actions** – 2,000 free minutes per month for private repositories. Good for scheduled checks, deployments, and lightweight data jobs.
- **Make** – free tier allows 1,000 operations per month. I use it only for simple glue between two web apps where I do not want to manage a server.
- **cron** – built into Linux and macOS. Task Scheduler on Windows. These run shell scripts on a schedule with no external service involved.
- **Python** and **Bash** – pre-installed on most Unix-like systems. I write small scripts for file manipulation, log parsing, and API calls.
- **SQLite** – a single file database. No server to install or pay for.

## A concrete workflow: website uptime and alerting

Here is one automation I run that costs nothing and has operated for months without intervention.

I monitor three personal websites. If any returns a status code other than 200, I want a message in a private Discord channel. I built this with a Bash script, cron, and a Discord webhook.

The script lives at `/home/user/scripts/uptime.sh`:

```bash
#!/bin/bash

URLS=("https://example.com" "https://example.org" "https://example.net")
WEBHOOK="https://discord.com/api/webhooks/.../..."

for URL in "${URLS[@]}"; do
  CODE=$(curl -o /dev/null -s -w "%{http_code}" --max-time 10 "$URL")
  if [ "$CODE" != "200" ]; then
    MESSAGE="⚠️ $URL returned $CODE"
    curl -X POST -H "Content-Type: application/json" \
      -d "{\"content\": \"$MESSAGE\"}" "$WEBHOOK"
  fi
done
```

I made it executable:

```bash
chmod +x /home/user/scripts/uptime.sh
```

Then I added a cron entry to run every five minutes:

```bash
*/5 * * * * /home/user/scripts/uptime.sh >> /home/user/logs/uptime.log 2>&1
```

Total monthly cost: $0. Total operations: 864 checks per month across three sites. The only thing I consume is a few minutes of CPU time and a small log file.

## How I decide what to automate

I do not automate everything. My rule is: if I do a task more than twice a week and it takes more than five minutes, it is a candidate. If it involves moving data between two services I already use, I check whether Make’s free tier can handle
