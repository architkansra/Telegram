# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I sold my first automation for $250. It took me three weekends to build, and the client never had to manually copy-paste a web form submission into a Google Sheet again. That single workflow saved them about five hours a week, and it proved to me that small businesses will pay to remove repetitive manual work even when the fix is simple.

Here is how I approach automation side hustles, the exact stack I use, and the one trade-off I wish someone had told me earlier.

## The services I actually sell

I do not build enterprise AI platforms. I build small, bounded automations that solve one painful manual task. The most common requests I get fall into three categories:

- **Lead intake:** Form submission triggers a record in Airtable, a Slack notification to the sales owner, a calendar event, and a follow-up email.
- **Invoice chasing:** A spreadsheet row marked "unpaid" triggers a reminder email and a Slack ping to the freelancer.
- **Content distribution:** A new blog post or product listing auto-posts to Twitter, LinkedIn, and a Telegram channel with formatted text.

Each project is scoped as a fixed-price build plus an optional monthly maintenance fee.

## My stack

I keep the toolbox small so I do not spend more time learning software than building solutions.

- **Make.com** (formerly Integromat) for complex multi-step workflows with conditional logic
- **Zapier** for simple two-app connections when speed matters more than cost
- **Airtable** as a lightweight database when the client needs a visual interface
- **Google Sheets** when the client already lives in spreadsheets and wants to keep it there
- **Gmail** and **Slack** for notifications and outgoing messages
- **Typeform** or **Tally** for client-facing intake forms

Most of my builds live entirely in Make.com because the scenario history makes debugging easier when a client calls three months later asking why a record did not create.

## My build process

Every automation follows the same five steps so I do not reinvent the wheel each time.

**Step 1: Record the manual process**
I ask the client to record a five-minute Loom video showing exactly how they do the task today. I watch for copy-paste steps, email forwarding, and manual data entry. Those are the automation candidates.

**Step 2: Map the trigger and actions**
I draw the flow on paper: what starts the automation (new row, new email, form submission), what happens next, and where exceptions go. If a step requires a human decision, I build a manual review step rather than trying to automate judgment.

**Step 3: Build with dummy data**
I connect the apps using test accounts and run the scenario five times with fake data. I check error handling: what happens if the email is missing? What happens if the spreadsheet is locked?

**Step 4: Handoff with documentation**
I record a three-minute walkthrough video showing the client how to turn the scenario on and off, where to find logs, and who to contact if it breaks. I also give them a one-page doc with the app connections and credentials they own.

**Step 5: Optional retainer**
I offer a monthly check-in for $75 to $150. I review scenario logs, reconnect any apps that required re-authentication, and adjust filters if their process changed. About 40 percent of clients take it.

## What I charge

When I started, I charged flat project fees between $300 and $600. Now I typically quote:

- **Simple two-step automation:** $400–$700
- **Multi-app workflow with error handling:** $800–$1,500
- **Monthly
