# Automation side hustles

# Selling Small Automations as a Side Hustle

I sell small automations to local businesses and solo operators as a side hustle. The work is repetitive by design: I find a manual process someone hates, connect two or three tools they already pay for, and charge a build fee plus a small monthly maintenance rate. I do not build enterprise platforms. I build narrow workflows that save someone five hours a week.

## The automations I actually sell

Most of my revenue comes from three repeatable templates:

1. **Lead intake to CRM.** A website form submission lands in Google Sheets, creates a record in Airtable, posts a Slack alert to the owner, and sends a confirmation email. I charge $400 to build it and $60 per month to keep it running.
2. **Invoice follow-up.** When a payment status in a spreadsheet changes to "unpaid" for more than seven days, the system drafts a reminder email and logs a task in Google Calendar. Build fee is $500; maintenance is $80 per month.
3. **Social comment capture.** Comments from an Instagram business account are pulled into a Google Sheet daily, tagged by keyword, and the owner gets a weekly digest email. Build fee is $350; maintenance is $50 per month.

I use Make.com for most of the logic because the visual scenario builder makes handover easier for non-technical clients. For steps Make cannot handle, I write small Python scripts and run them on a $5-per-month virtual private server. I keep Airtable and Google Sheets as the "database" layer because clients can edit them without breaking the automation.

## How I find clients

I do not advertise on job boards. I look for businesses that are already using a stack I recognize—usually Google Workspace, Slack, and some kind of form or scheduling tool—and I send a short, specific message.

My outreach template looks like this:

> Hi [Name],
>
> I noticed you’re using [Tool] for [process]. I built a small automation that moves [data] from [Tool A] to [Tool B] and sends a Slack alert when [trigger happens]. It takes about ten minutes to set up and saves roughly five hours a week.
>
> I can show you a 3-minute video of it running. If it looks useful, I can build a version for your account.
>
> Best,
> [My name]

I attach a Loom video of the automation running in a sandbox account. The video matters more than the text because it proves the thing works before we talk about money.

## Pricing and scope

I separate the build fee from the maintenance fee. The build fee covers discovery, building, testing, and one handover call. The maintenance fee covers monitoring, fixing breaks when an API changes, and minor tweaks. I do not offer unlimited edits for the monthly rate. If a client wants a new branch added to the workflow, that is a new build fee.

I usually cap myself at three active maintenance clients. Any more than that and the side hustle starts feeling like a second job.

## The handover process

Once the automation is built, I record a five-minute Loom video walking the client through:

- Where the data lives
- What triggers each step
- How to pause or turn it off
- Who to email if something breaks

I also give them a read-only link to the Make scenario so they can see the logic without changing it. After the handover call, I transfer ownership of the scenario to their account if they have one, or I keep it under mine and bill them monthly for access.

## One honest limitation

The trade-off is that cheap monthly maintenance turns me into on-call support. When a third-party service changes its authentication or a webhook URL breaks, the client expects it fixed quickly for $
