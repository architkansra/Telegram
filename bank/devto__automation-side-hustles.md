# Automation side hustles

# How I Built a Side Hustle Selling Small Automations

The first automation I sold was a $150 script that moved form submissions from a website into a Google Sheet and sent a Slack notification. It took me three hours to build, including the back-and-forth emails. I was already doing similar work at my day job, so packaging it as a side service felt obvious. What I did not expect was how many small business owners pay for the removal of one annoying manual task.

I now run a small automation side hustle alongside full-time employment. I do not build enterprise platforms or AI agents. I build narrow, boring workflows that save someone five to ten hours a week.

## What I actually sell

Most of my projects fall into three categories:

- **Lead intake:** A website form or email inquiry lands in Airtable, gets assigned to a salesperson, and triggers a follow-up email. I charge between $300 and $600 for setup.
- **Invoice tracking:** Gmail parses PDF attachments, extracts totals into Google Sheets, and flags overdue items. These projects range from $500 to $900 depending on how many email senders are involved.
- **Data cleanup:** A client exports a messy CSV from legacy software. I write a Python script that standardizes names, dates, and SKUs, then outputs a clean file. Flat fee is usually $700 to $1,100.

I keep a rate card simple: simple Zapier connections start at $200, multi-step Make scenarios with error handling start at $600, and custom Python scripts start at $800. Maintenance, when I offer it, is $100 per month per workflow.

## My stack

I use a small, repeatable toolset so I am not learning new software for every client:

- **Make** for visual workflows with conditional logic and error handling.
- **Zapier** for very simple two-app connections where speed matters more than cost.
- **Airtable** as a lightweight database when the client does not have one.
- **Google Apps Script** for free automations inside Google Workspace.
- **Python with BeautifulSoup or Selenium** when a website has no API and I need to scrape or submit data.

I avoid building on top of platforms that change their pricing monthly or require a proprietary certification to use.

## How I find work

I do not run ads. Most clients come from three places:

1. **Local small businesses.** I walk into a shop, ask what they do manually every Friday morning, and offer to automate it. A boutique inventory count or a real estate agent’s listing pipeline works well.
2. **Niche online communities.** I answer questions in forums where people complain about copying data between two tools. I do not post links to my services; I describe how I solved a similar problem and invite direct messages.
3. **Referrals from past clients.** One automation usually reveals three more manual processes inside the same business.

## My project process

Every engagement follows the same steps so I do not spend more time managing than building:

1. **Discovery call.** I ask the client to show me the task they hate doing. I look for repetition, copy-pasting, and moving data between two apps.
2. **Record the workflow.** I ask them to record a Loom video doing the task once. I watch it at 1.5x speed and map the steps.
3. **Build in a sandbox.** I build the automation using dummy data, not their live production data.
4. **Handoff and documentation.** I record a five-minute video showing how to turn it on, where the logs live, and what to do if it breaks.
5. **Thirty-day bug window.** I fix issues caused by my build for free after handoff. Anything after that
