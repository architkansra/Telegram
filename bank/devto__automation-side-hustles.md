# Automation side hustles

# How I Run a Small Automation Side Hustle Without Quitting My Day Job

I build small automations for solo founders and local service businesses. Not enterprise workflows. Not AI agents that replace departments. Just simple connections between tools they already use, usually saving them five to ten hours of manual data entry per week.

My stack is boring on purpose: Make.com for the logic, Airtable or Google Sheets as the database, Gmail and Slack for notifications, and Typeform for intake. I started with one client paying a $150 setup fee plus $40 per month for upkeep. Now I have four clients on that same model, which brings in roughly $600 a month for about six hours of work per week.

Here is how I pick a project, build it, and keep it running.

## 1. Find a task that happens the same way every time

I look for processes that meet three conditions:

- The task repeats at least once a week.
- It moves data between two apps the client already pays for.
- A mistake costs them money or time, but not their reputation.

A typical example: a cleaning service takes booking requests through Typeform, copies the details into Google Sheets, then sends a confirmation email in Gmail. That is a perfect automation candidate because the steps never change.

## 2. Map the manual process before touching any tool

I ask the client to record a Loom video of themselves doing the task once, then I write out each step in plain language:

1. New Typeform submission arrives.
2. Copy name, email, and address into Google Sheets row.
3. Send Gmail confirmation with attached PDF welcome guide.
4. Add client to Slack channel `#new-bookings`.

If any step requires human judgment—like deciding whether a lead is qualified—I do not automate it. I only automate the movement of data after the decision is made.

## 3. Build in Make.com with dummy data

I build the workflow in Make.com using test records, never live client data. A basic scenario looks like this:

- **Trigger:** Typeform > New submission
- **Action 1:** Google Sheets > Add a row
- **Action 2:** Gmail > Send email using a template
- **Action 3:** Slack > Send channel message

I run the scenario five times with fake submissions to catch missing fields or formatting errors before connecting it to the client’s real accounts.

## 4. Charge for setup and maintenance

My pricing is flat and predictable:

- **Setup fee:** $150–$300 depending on the number of steps
- **Monthly maintenance:** $40 per workflow

The maintenance fee covers fixing broken connections when an app updates its API or when a client adds a new column to their spreadsheet. Without that monthly fee, one broken automation turns into an unpaid support ticket.

## 5. Hand off with a two-minute video

I record a short Loom video showing the client how the automation works and where to find the logs if something stops running. I also give them a one-page document with:

- The scenario name in Make.com
- The apps connected
- Who to contact if emails stop sending

Most clients never open the document, but having it reduces follow-up messages.

## The honest trade-off

Automation side hustles sound passive, but they are not. The hardest part is reliability, not building. When an API key expires or a spreadsheet column gets deleted, the workflow breaks silently. If I am not monitoring the Make.com execution logs, the client discovers the breakage before I do. I learned to schedule a fifteen-minute check every Monday morning, or I risk refunding a monthly fee for a service that stopped working two weeks earlier.

## How to start this week

Pick one business you already know. Ask them what they copy and paste between apps every Friday afternoon
