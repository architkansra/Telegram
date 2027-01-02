# Automation side hustles

# I Turned Boring Office Tasks into a Side Hustle Selling Automations

The first automation I sold was a 20-minute workflow that moved website form submissions into a Google Sheet and posted a Slack alert. I charged $150. It took me about two hours to build, test, and hand off, including the email back-and-forth. That single job paid for my Make.com subscription for the next six months.

I run this side hustle alongside a full-time job. I do not build enterprise software or complex AI agents. I sell small, specific automations to small businesses and freelancers who are tired of copying and pasting data between apps.

## The service I sell

Most clients do not want a "digital transformation." They want one annoying task to stop eating their afternoon. Common examples I have built:

- New inquiry forms added to a CRM and assigned to a salesperson in round-robin order
- Invoices downloaded from email attachments and saved to a folder with a consistent filename
- Event registrations added to a spreadsheet and added to a mailing list
- Social media captions pulled from an Airtable base and scheduled to a buffer
- Support tickets sorted by keyword and routed to different email addresses

The pattern is always the same: a human is manually moving information from Tool A to Tool B. I replace that human with a scenario that runs on a schedule or triggers on an event.

## My stack

I keep the tool list short so I am not maintaining ten different platforms.

- **Make.com** (or Zapier) for the workflow logic
- **Google Sheets** or **Airtable** as the lightweight database
- **Gmail** or **Outlook** for triggers and notifications
- **Slack** or **Discord** for internal alerts
- **Tally** or **Typeform** for client-facing intake forms
- **Loom** for recording handoff videos

I rarely write custom code. If I need something beyond no-code, I use a Python script hosted on a cheap VPS, but I try to avoid that because it adds maintenance.

## How I find and price work

I do not bid on freelance marketplaces anymore. I found that competing on price with overseas agencies drove rates down too far. Instead, I look for local service businesses—accounting firms, cleaning companies, boutique marketing agencies—and ask one question: "What spreadsheet do you update every Monday morning that you hate?"

When I find the task, I record myself doing it manually once, then build the automation in Make. I present the client with a before-and-after: here is the 45 minutes you spend every week, here is the two-minute setup that replaces it.

Pricing structure:

- **Build fee:** $250 to $800 per automation, depending on the number of steps and apps involved
- **Maintenance retainer:** $40 to $120 per month to monitor for broken connections and update credentials
- **Training/handoff:** Included in the build fee; I record a five-minute Loom video showing the client how to turn it off or tweak a filter

I aim for two to three builds per month. That adds up to roughly $1,000 to $2,000 in side income without interfering with my primary job.

## The build process, step by step

1. **Shadow the task.** I watch the client perform the manual work once and note every click, copy-paste, and decision point.
2. **Map the apps.** I write down the trigger app, the action apps, and any data transformations needed (date formatting, capitalization, removing duplicates).
3. **Build in Make.** I create the scenario using modules, test it with dummy data, then run it with real data while the client watches.
4. **Add error handling.** I set up
