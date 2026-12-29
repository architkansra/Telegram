# Automation side hustles

# Building Repeatable Automation Side Hustles

I sell small automations to solo founders and small teams. Not enterprise workflows. Not AI agents that promise to run your business. Just repetitive manual tasks moved from a human to a script.

My first client paid $350 to move form submissions from Tally into Airtable and send a Slack alert. It took me six hours. A reporting pipeline that pulls data from three Google Sheets tabs, formats it, and emails a PDF to stakeholders billed at $900 flat plus $150 monthly maintenance.

Here is how I structure the work, the tools I use, and where it falls short.

## The services I actually sell

I stick to three patterns because they are easy to scope and hard to over-engineer:

1. **Lead intake**: Form submission → CRM or spreadsheet → notification → calendar booking.
2. **Data sync**: Two apps that do not talk to each other get synced on a schedule or trigger.
3. **Report assembly**: Pull from sources, format into a document or email, and deliver on a cadence.

I do not build custom software. I glue existing tools together.

## The stack I keep on repeat

- **Make** (formerly Integromat): The core logic layer. I use it because the visual scenario builder makes debugging faster than writing glue code from scratch, and the free tier handles low-volume testing.
- **Airtable**: Acts as the lightweight database when a client needs more structure than a spreadsheet but less overhead than SQL.
- **Google Sheets**: The default for clients who already live in spreadsheets and just want rows to appear without manual copy-paste.
- **Gmail and Slack**: Notification endpoints. Almost every automation ends with a message somewhere.
- **Tally or Typeform**: Intake forms that trigger the first step.

I avoid writing custom Python or Node.js unless the client already has a developer on staff. Maintaining custom code turns a side hustle into a part-time job.

## How I price and scope

I quote flat project fees plus optional monthly maintenance.

- **Simple sync**: $300–$600 one-time, two to four hours of build time.
- **Multi-step lead intake**: $600–$1,200 one-time, six to ten hours.
- **Monthly maintenance**: $100–$200 per month, covering broken connections, API changes, and minor logic tweaks.

I scope by the number of steps in the scenario, not by the client’s company size. A five-step Make scenario for a freelancer takes the same effort as one for a 20-person agency.

## Finding work without cold outreach

I do not run ads or send cold emails. I post screenshots of finished automations—blurred for privacy—on LinkedIn and Twitter with a one-sentence explanation of the problem it solved. I also answer questions in Make and Airtable community forums. When someone asks how to connect two apps, I reply with a short Loom video showing a possible scenario. A small percentage of those conversations turn into paid projects.

Referrals come from accountants and bookkeepers. They see clients entering the same data into three different systems and are happy to hand off the fix.

## A build I can walk through

A client needed every new Tally form submission to create an Airtable record, assign a status based on the service dropdown, and post a message in a private Slack channel.

1. Tally webhook triggers the Make scenario.
2. Make searches Airtable to see if the email already exists.
3. If new, it creates a record. If existing, it updates the last-contacted date.
4. A router checks the service field: “Design” goes to one Slack channel, “Copy” to another.
5. The scenario ends after the Sl
