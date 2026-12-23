# Automation tips

# Automation tips that cut my busywork in half

I run a one-person online business, and these four automations save me roughly six hours a week.

1. Email triage with filters. In Gmail I use labels and filters to auto-archive receipts, route client emails to a "Needs reply" folder, and forward invoices to my bookkeeper. Setup took 45 minutes once.

2. Zapier for handoffs. When a new Stripe payment lands, Zapier creates a Notion task, sends a Slack message, and emails a welcome template. No code required.

3. Text expansion. I use Espanso, which is free and open source, for snippets like addresses, Calendly links, and common replies. Typing ";intro" expands to my standard intro paragraph.

4. Scheduled backups. A small Python script runs on a schedule to back up my Notion export and Google Drive to a local drive. It took an afternoon to write and saved me from one scare.

Trade-off: automation breaks silently. I review logs weekly and keep a manual fallback for anything money-related. Don't automate what you can't verify.
