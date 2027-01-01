# Zero-cost automation playbooks

# I Built Three Automation Playbooks That Cost Zero Dollars

The first automation I ever built cost me $0 and saved me roughly six hours a week. It took form submissions from a website, dropped them into a Google Sheet, and sent me a Slack message. I never entered a credit card. I used a free tier, a spreadsheet, and a Sunday afternoon.

Most people assume automation requires a monthly subscription. It does not. It requires a trigger, an action, and a willingness to work inside limits. Below are the three zero-cost playbooks I still run, the exact tools I use, and the trade-off you have to accept to keep them free.

## Playbook 1: The Lead Router

This is the workhorse. It captures inbound interest, sorts it by priority, and notifies the right person without a human touching the data.

**Tools:** Google Forms, Google Sheets, Make.com (free tier), Slack (free workspace)

**Steps:**
1. Create a Google Form with fields for name, email, company, budget range, and service interest.
2. Connect the form to a Google Sheet so every response lands in a row.
3. In Make.com, create a scenario that watches the Google Sheet for new rows. The free tier gives you 1,000 operations per month, which is enough for roughly 200 to 250 form submissions depending on how many steps you add.
4. Add a filter: if the budget range is above a certain number, route the row to Sheet tab "High Priority." Otherwise, route it to "Standard."
5. Add a Slack module that posts a message to a private channel with the lead’s name and a link to the row.
6. Add a Gmail module that sends an internal alert to the sales owner.

**Concrete numbers:** At 100 leads per month, this scenario uses roughly 400 operations. That leaves 600 operations for other automations before you hit the Make.com free ceiling.

## Playbook 2: The Content Echo

When I publish something, I want it mirrored to a secondary channel without me copying and pasting links. This playbook watches a feed and pushes updates elsewhere.

**Tools:** RSS feed, Make.com (free tier), Gmail, Telegram (free bot)

**Steps:**
1. Set up an RSS module in Make.com to watch your blog or publication feed. Set it to check once every 15 minutes.
2. Add a filter so it only processes items published after the scenario was activated. This prevents old posts from flooding your channel.
3. Use a Gmail module to send yourself a digest email with the title, excerpt, and link.
4. Use a Telegram bot module to post the same information to a private channel or group you own. Telegram bots are free to create and use for personal channels.

**Concrete numbers:** If you publish twice a week, this scenario consumes fewer than 50 operations per month. It sits comfortably inside the free tier indefinitely.

## Playbook 3: The Client Intake Factory

Once a lead says yes, the onboarding paperwork usually becomes manual busywork. This playbook turns a signed agreement into a folder, a task, and a welcome email.

**Tools:** DocuSign free trial alternative (use HelloSign free tier or a signed PDF upload to Google Drive), Google Drive, Google Docs, Notion (free plan), Gmail

**Steps:**
1. Use a Google Form where the client uploads their signed agreement and enters their project details.
2. When the form submits, Make.com watches the new row.
3. The scenario creates a folder in Google Drive named after the client and date of onboarding.
4. It generates a Google Doc from a template (onboarding checklist, scope of work, payment schedule) and drops it into that folder.
