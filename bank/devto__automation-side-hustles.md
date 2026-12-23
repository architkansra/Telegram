# Automation side hustles

# I Sell Small Automations to Local Businesses

The first automation I sold was a lead-capture bridge between a Typeform and a Google Sheet. It took six hours to build and debug, and the client paid $400. I still use that same pattern today for other clients, just with different tools.

Most of my side-hustle revenue comes from solving one specific problem: a business owner is manually copying data from one place to another, and they hate it. I find the repetition, map the data flow, and build a system that moves the information without human intervention.

## What I actually build

I keep the scope small. A single automation usually does one of three things:

- **Lead intake.** A website form submission gets added to a spreadsheet, tagged in a CRM, and triggers a Slack notification to the owner—all within thirty seconds.
- **Invoice follow-up.** When a payment is overdue in accounting software, the system sends a reminder email and logs the attempt in a tracking sheet.
- **Inventory sync.** Product quantities update across two platforms (for example, a marketplace and a local point-of-sale system) so the owner doesn't oversell.

I rarely build anything more complex than a five-step workflow. The simpler the automation, the easier it is to hand off and the less likely it is to break.

## My stack

I use a mix of no-code and light-code tools depending on the client's budget and technical comfort.

- **Make** for multi-step workflows with conditional logic. It costs less than Zapier at higher volumes and gives me more control over data formatting.
- **Zapier** when the client needs something dead simple and is willing to pay a monthly premium for it.
- **Airtable** as a lightweight database when the client wants to view and edit records in a spreadsheet-like interface.
- **Google Apps Script** for free automations inside Google Workspace, especially when the client already lives in Gmail and Sheets.
- **Python with BeautifulSoup** for occasional scraping jobs, though I try to avoid scraping because it breaks when a website changes its layout.

## Pricing and client acquisition

I charge flat fees for builds and monthly retainers for maintenance.

- **Build fee:** $300 to $1,200, depending on the number of apps involved and whether I need to write custom code.
- **Maintenance:** $50 to $150 per month to monitor error logs, fix broken connections, and make small tweaks.

Most of my clients come from local business Facebook groups and cold email. I search for posts where someone complains about manual data entry, then I reply with a short video showing a similar automation I built for a different industry. I do not post about "passive income" or "make money while you sleep." I talk about saving five hours a week on copying and pasting.

## A typical project, step by step

Here is the exact process I follow for a standard lead-intake automation:

1. **Record the manual task.** I ask the client to show me their current workflow over a screen share. I note every click, every copy-paste, and every place where they make a decision.
2. **Map the data.** I draw a simple diagram: source app, trigger event, data fields, destination app, and any filters (for example, only send leads from a specific zip code).
3. **Build in Make.** I connect the apps using their official modules, set up the trigger, and map each field. I use dummy data first so no real customer information gets exposed during testing.
4. **Add error handling.** I configure Make to email me if a module fails, so I find out before the client does.
5. **Document and hand off.** I record a five-minute Loom video showing how to turn the automation on and off, where to find the logs
