# Automation side hustles

# Automating Side Hustles

I have turned repetitive online tasks into a small revenue stream by building simple scripts and leveraging low‑cost services. Below is the workflow I follow, the tools I use, and the trade‑off I keep in mind.

## Identify a repeatable task
I look for activities that consume at least an hour each week and involve manual data entry, file conversion, or content publishing. Examples include:
- Gathering product listings from multiple marketplaces.
- Formatting blog posts for SEO.
- Sending personalized outreach emails to a growing list.

## Choose a toolset
I start with a language I know well and a platform that can run the script unattended.

- **Python** for scripting – I use version 3.11 and the `requests` library for HTTP calls.
- **Zapier** or **Make** for no‑code automations when a full script isn’t needed.
- **Google Cloud Functions** or a cheap **DigitalOcean droplet** ($5/month) to host the code.
- **GitHub Actions** for scheduled runs (cron‑style) without managing a server.

## Build the automation
1. **Map the workflow** – I draw a quick flowchart of each step, noting inputs and outputs.
2. **Write the script** – I create a Python file that:
   - Logs into the target site using an API key.
   - Pulls the required data (e.g., 200 product titles per run).
   - Transforms the data into the desired format (CSV, JSON).
   - Posts the result to a Google Sheet or a WordPress site via its REST API.
3. **Test locally** – I run the script on my laptop and verify the output with a sample of 10 items.
4. **Schedule the run** – I set a GitHub Action to trigger every 24 hours at 02:00 UTC. The action pulls the latest code, runs the script, and logs success or failure to a Slack webhook.
5. **Monitor and iterate** – I check the Slack log once a week; if a site changes its HTML, I update the parsing logic.

## Concrete results
- I process roughly 1,200 product listings each week, which saves me about five hours of manual browsing.
- The script runs without error 96 % of the time; the remaining 4 % requires a quick manual fix.
- Revenue from the side hustle averages $500 per month, derived from affiliate commissions on the listed items.

## Honest limitation
The biggest trade‑off is maintenance. When a target website updates its layout, the parsing script breaks, and I must spend additional hours debugging. This occasional upkeep reduces the “set‑and‑forget” appeal, especially for non‑technical users.

## Summary
By focusing on tasks that are repetitive, using a language I’m comfortable with, and scheduling runs through a free CI service, I have created a reliable side income. The process is repeatable, requires modest upfront effort, and can be scaled by adding more scripts for other niches. The main drawback is the need for periodic updates when the underlying services change.
