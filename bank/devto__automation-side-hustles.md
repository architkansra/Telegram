# Automation side hustles

# I Run a $1,200-Month Automation Side Hustle With Three Clients

The first automation I sold took four hours to build and earned me $400. A local marketing agency needed a way to move new contact form submissions from Typeform into their CRM, notify the sales team in Slack, and log everything in a spreadsheet for weekly reporting. They were doing it manually every morning. I connected Typeform to Airtable via Make.com, added an email verification step, routed a Slack alert to their sales channel, and appended a row to Google Sheets. They paid half upfront and half on delivery.

I now maintain three similar workflows and bring in about $1,200 per month for roughly five hours of weekly work. Here is how I structured it, what tools I use, and where it falls short.

## The repeatable offer

I do not sell "automation consulting." I sell one specific outcome: move data from Point A to Point B without human copy-pasting. My standard package is:

- **Setup fee:** $300 to $500 per workflow
- **Maintenance:** $50 per month per workflow
- **Scope:** One trigger, up to four actions, one error-handling path

This keeps sales conversations short. Clients either have the problem or they do not. If they need custom API work or multi-branch logic, I quote it separately.

## Tools I actually use

- **Make.com** (formerly Integromat): The core builder. I use the free tier for testing and the Core plan at $9 per month for active client scenarios.
- **Airtable:** Acts as the lightweight database and CRM for most clients.
- **Google Sheets:** Used when clients want a simple export they can open in Excel.
- **Slack:** For real-time notifications to teams.
- **Gmail / Outlook:** For sending automated status emails.
- **Hunter.io:** For email verification when lead enrichment is part of the flow.

My monthly tool cost stays under $30 across all three clients.

## How I build a workflow in five steps

**Step 1: Record the manual process.** I ask the client to show me exactly what they do when the event happens. I write down every click, every field they copy, and every person they notify. If they cannot describe it in under ten minutes, the process is too messy to automate yet.

**Step 2: Map it in Make.com.** I create a scenario with one trigger module—for example, "Watch Records" in Airtable or "Watch Responses" in Typeform. Then I add action modules in sequence: validate, transform, create, notify.

**Step 3: Add one safety net.** I always include a router that sends failed operations to a dedicated Airtable table called "Errors." If an email is malformed or an API key expires, the scenario does not die silently. It logs the error and I get an email.

**Step 4: Run it live with the client watching.** I share my screen and trigger the automation with real data while they observe. This catches edge cases I missed, like blank fields or duplicate records.

**Step 5: Hand over documentation.** I record a five-minute Loom video showing how to turn the scenario on and off, where to find error logs, and who to contact if something breaks. I do not give clients editor access to my Make.com account. They get read-only visibility or a screenshot of the setup.

## How I find clients

I look for businesses that already use two or three cloud tools but have no one connecting them. Real estate agents, recruiting firms, and e-commerce sellers fit well. I reach out with a specific observation, not a pitch.

Example message: "I noticed you use Typeform for intake and Airtable for tracking. Are you copying submissions by hand, or do you have
