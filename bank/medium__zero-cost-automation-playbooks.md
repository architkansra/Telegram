# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks for Online Earning

I started automating my online earning workflows with exactly zero dollars in software budgets. The first thing I automated was a lead intake form that used to eat my Saturday mornings. I copied submissions by hand from a Google Form into a spreadsheet, then typed individual Gmail replies. After three weekends of that, I built a free automation chain and never went back.

Here are the three playbooks I still run, the exact tools I use, and the one trade-off you need to accept before you start.

## Playbook 1: The Lead Router

This playbook captures new inquiries, qualifies them by budget, and sends the right reply without you touching the inbox.

**Tools:** Google Forms, Google Sheets, Make.com (free tier), Gmail.

**Steps:**

1. Create a Google Form with fields for name, email, service interest, and monthly budget.
2. Link the form to a Google Sheet so every submission lands as a new row.
3. In Make.com, create a scenario that watches the Google Sheet for new rows.
4. Add a filter: only continue if the budget column is greater than or equal to 500.
5. Add a Gmail module that sends a templated reply to the email address in the row.
6. Add a Google Sheets module that updates the status column to "Contacted."

I run this on roughly 40 submissions per month. It saves me about two hours each week, and it cost nothing to set up beyond the time I spent building the scenario.

## Playbook 2: The Follow-Up Sequence

Most online earning income lives in the follow-up, not the first contact. This playbook makes sure no lead goes cold.

**Tools:** Google Sheets, Gmail, Make.com (free tier).

**Steps:**

1. Set up a Google Sheet with columns for contact name, email, last contact date, next follow-up date, and status.
2. In Make.com, create a scheduled scenario that runs once per day.
3. Use a search module to find rows where the next follow-up date has passed and the status is not "Closed."
4. For each matching row, send a Gmail draft using the contact's name and email.
5. Update the next follow-up date column by adding seven days.
6. If a contact replies, manually change the status to "Closed" so the sequence stops.

I keep about 60 active contacts in this sheet. The daily check takes seconds, and it prevents the kind of silent lead loss that used to cost me real money.

## Playbook 3: The Delivery Trigger

When someone buys a digital product or books a low-ticket offer, they need their access details immediately. This playbook delivers them automatically.

**Tools:** Gumroad (or any platform that sends webhook notifications), Make.com (free tier), Gmail.

**Steps:**

1. Configure your sales platform to send a webhook notification whenever a purchase completes.
2. In Make.com, create a scenario triggered by that webhook.
3. Extract the buyer's email and product purchased from the webhook payload.
4. Use a Gmail module to send the corresponding access link or PDF.
5. Log the transaction in a Google Sheet for your records.

This handles delivery at any hour without me being online. On a typical month, it processes between 15 and 30 automated deliveries.

## The Numbers

Across all three playbooks, I spend roughly $0 per month on software. Make.com's free tier covers the operation volume I described above. Google Sheets, Gmail, and Google Forms are free. The only resource I spend is setup time: about four hours to build the first router, then roughly one hour for each subsequent playbook.

## The Honest Limitation

Free automation tiers have operation limits. If your lead volume jumps
