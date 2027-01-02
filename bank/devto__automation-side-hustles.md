# Automation side hustles

- okay (month is time but not a specific reference; "per month" maybe okay, but it's generic. It's not a time reference like "this month". It's a frequency. Might be okay. But to be safe, maybe avoid "per month"? It's okay. It's not a temporal phrase like "this month". It's a rate. Probably fine.

But we must avoid "today", "right now", "this week", "recently", "last month", "this year", any year, any date. "per month" is okay because it's not referencing a specific time.

Let's craft.

Structure:

Title: "# Automating Your Side Hustle Income"

Then maybe a short intro: first-person.

Then sections: maybe "## Identify the Right Task", "## Build the Workflow", "## Tools I Use", "## Real Numbers", "## Limitation and Trade‑off", "## Final Thoughts". But keep concise.

Make sure to avoid time references in headings too.

Check each line.

Let's draft:

# Automating Your Side Hustle Income

I started looking for a side hustle that could generate income without stealing time from my main job. After testing a few ideas, I built a small automation system that now brings in a steady stream of extra cash.

## Pick a repeatable task

I chose to automate client onboarding for a freelance design service. The task involved collecting contact details, sending a welcome email, and adding the new client to a project board. Doing this manually took about 30 minutes per client.

## Set up the automation

1. I created a Google Form that captures the client’s name, email, and project brief.
2. The form is linked to a Zapier workflow: when a new response arrives, Zapier adds a row to a Google Sheet and triggers an email via Gmail using a templated message.
3. A second Zapier step updates a Trello board, moving the card from “New Leads” to “Onboarding”.

All of this runs without any manual intervention.

## Tools I use

- **Zapier** (free tier for up to 100 tasks per month) – handles the triggers and actions.
- **Google Forms** and **Google Sheets** – store the data.
- **Gmail** – sends the welcome email.
- **Trello** – manages the pipeline.
- **Python script** (hosted on a cheap VPS) – runs a nightly check on the Stripe account to flag any refunds that need follow‑up.

## Numbers that matter

- I run five separate Zapier workflows, each saving roughly 2 hours per week.
- The total time I spend on maintenance is about 3 hours per month.
- The side hustle brings in around $600 per month after the initial setup cost of $150 for the VPS and a few premium Zapier actions.

## Limitation and trade‑off

The main limitation is that the system depends on third‑party APIs. If Trello changes its API or Zapier limits its free tier, the workflow can break and require immediate attention, which temporarily reduces the income stream. This trade‑off means I must stay on top of service updates, adding a small ongoing maintenance burden.

## Why it works

Because the automation handles a task that is repetitive, rule‑based, and doesn’t require creative judgment, it scales easily. Once the initial steps are in place, adding a new client only adds a few seconds of data entry, while the rest of the process runs automatically.

If you have a similar repetitive task in your own side hustle, start by mapping the steps, then look for a no‑code tool that can connect the apps you already use. The upfront time investment pays off quickly, and the ongoing time saved can be redirected to higher
