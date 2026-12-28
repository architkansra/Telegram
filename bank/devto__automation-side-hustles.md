# Automation side hustles

# I Run a One-Person Automation Side Hustle — Here’s What Actually Works

The first automation I sold moved Typeform entries into Airtable and sent Slack alerts. I charged $300 for it. It took six hours to build and two hours to explain to the client. Since then, I’ve sold twenty more setups ranging from $250 to $1,200 each. None of them required a computer science degree.

An automation side hustle means finding a task a business does manually every day—copying form submissions into a spreadsheet, emailing invoices, posting the same update to three channels—and building a system that does it without human intervention. The businesses don’t need a full-time developer. They need someone who can connect the tools they already own.

## The Stack I Use

I keep my toolbox small. Everything I sell runs on this combination:

- **Make.com** (formerly Integromat) for the workflow logic. I prefer it over Zapier for multi-step scenarios because the visual builder makes it easier to show a client exactly where data is going.
- **Airtable** as the lightweight database when a Google Sheet gets too messy.
- **Google Sheets** for simple lists and client-facing dashboards.
- **Gmail** and **Slack** for notifications and outgoing messages.
- **Typeform** or **Tally** for intake forms.
- **Stripe** for payment triggers when the automation needs to know someone paid.

I do not write custom Python scripts unless a client specifically needs PDF manipulation, and even then I try to find a no-code module first. The less custom code I ship, the less I have to maintain.

## A Real Workflow Example

Here is one setup I have sold three times to different clients:

**Scenario:** A service business receives client intake through a web form. Someone manually copies the submission into a spreadsheet, then sends a welcome email, then notifies the team in Slack.

**The build:**
1. The client publishes a Typeform.
2. A Make scenario watches for new Typeform entries.
3. When one arrives, Make creates a record in Airtable with the client name, email, service type, and submission date.
4. Make sends a Gmail template to the client with their next steps.
5. Make posts a summary message to a private Slack channel.
6. If the Airtable record is marked “urgent,” Make sends a second Slack message to the owner’s direct messages.

**Time to build:** Four hours, including testing with dummy submissions.
**Price charged:** $450 flat.
**Ongoing maintenance:** None, unless the client changes their form fields.

## What I Charge and What It Costs

I price by the project, not by the hour. A simple two-app sync starts at $250. A multi-step scenario with conditional logic and error handling runs $600 to $1,200. I do not offer hourly support unless the client asks for it.

My monthly overhead is roughly $90: Make’s core plan, Airtable Plus, and a domain for a landing page that explains what I do. I keep three to four active clients at a time. More than that and I spend all my time fixing things instead of building new ones.

When I hand off a build, I record a ten-minute Loom video walking the client through the scenario. I also write down which fields they are allowed to edit and which ones will break the automation if touched.

## How to Start Without Quitting Your Job

Pick one boring task you have done yourself, or one you’ve watched a friend do at work. Map it out on paper: trigger, action, result. Build it in Make using free-tier accounts. Show it to the person who does the task manually. If they say “this would save me time,” you
