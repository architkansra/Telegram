# Automation side hustles

# Building Repeatable Automation Side Hustles

I built my first paid automation by connecting a Typeform to a Google Sheet and sending a Slack alert whenever a new lead arrived. The client paid $400 for the setup and $150 a month to keep it running. That single workflow took me about six hours to build and test, and it required zero custom code. Since then, I have run a small portfolio of automation side hustles for solo founders and small service businesses.

Here is how I choose what to build, what tools I use, what I charge, and where the model breaks down.

## What I actually sell

Most small businesses do not need an AI strategy. They need one repetitive task moved from a human to a computer. The automations I sell most often fall into four categories:

- **Lead routing:** A website form submission gets parsed, enriched with a company domain lookup, added to a CRM, and routed to the right salesperson via email or Slack.
- **Invoice parsing:** PDFs dropped into a folder get converted to line items in a spreadsheet, matched against a client list, and flagged for payment follow-up.
- **Content cross-posting:** A blog post or newsletter gets published once and automatically reformatted for three other platforms with platform-specific image sizes and captions.
- **Abandoned cart recovery:** A store platform triggers an email sequence when a checkout is started but not completed, with dynamic product names and discount codes.

I do not sell "automation" as a vague concept. I sell a specific outcome: "When X happens in Tool A, do Y in Tool B and notify me in Tool C."

## My stack

I keep the toolbox small so I can support what I build without hiring developers.

- **Make.com** for visual workflow logic and multi-step scenarios. It handles webhooks, routers, and iterators better than most no-code tools for the price.
- **Zapier** only when a client already pays for it and needs a simple two-step connection.
- **Airtable** as a lightweight database when the workflow needs to store state between runs.
- **Google Sheets** when the client wants to see and edit the raw data themselves.
- **Gmail and Microsoft Outlook** for sending and receiving the actual messages.
- **Stripe** for billing my own clients and for parsing payment webhooks inside client workflows.
- **Python scripts on AWS Lambda** for the rare cases where Make cannot parse a file type or needs a custom calculation.

I avoid building on top of platforms with unstable public APIs or no webhook support. If I have to poll an endpoint every five minutes, I do not take the job.

## A concrete example: lead intake automation

This is a workflow I have replicated for three different clients with only minor changes.

**Trigger:** A new submission arrives in Typeform.

**Step 1:** Make.com catches the webhook payload and extracts the email, company name, budget range, and selected service.

**Step 2:** A module looks up the company domain in Clearbit to estimate company size and industry. If the lookup fails, the workflow continues with the raw domain only.

**Step 3:** A router checks the budget range. Under $5,000 goes to the junior sales rep. Over $5,000 goes to the senior sales rep. Anything unclassified goes to a general inbox.

**Step 4:** The lead is added to an Airtable base with status "New" and a timestamp.

**Step 5:** A Slack message is posted to the #sales channel with the lead details and a link to the Airtable record.

**Step 6:** An email is sent to the assigned rep with a template that includes the lead's answers.

Total setup time: about eight hours including testing with dummy submissions. Monthly maintenance: usually under one hour unless the client changes their
