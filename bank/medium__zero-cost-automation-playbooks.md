# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: How I Run a Solo Business on Free Tools

I run a one-person consulting practice with fifteen active automations, and none of them cost me a dollar in software fees. The stack is boring on purpose: Make (formerly Integromat), Zapier's free tier, Notion, Google Sheets, Airtable's free plan, and a handful of native integrations. The point of this piece is not to sell you a tool. It is to hand you the playbooks I actually use, with the exact triggers, actions, and failure points, so you can rebuild them without paying for a premium subscription.

## The Rule I Follow Before Building Anything

Every automation starts as a manual task I have done at least ten times. If I have not done it ten times, I do not know the edge cases, and the automation will break on the first weird input. I keep a single Google Sheet called "Manual Loops" with three columns: task, time per occurrence, and frequency per month. Anything that scores above thirty minutes a month gets considered. Anything below that stays manual, because the maintenance cost of a brittle automation exceeds the savings.

## Playbook 1: Lead Capture to CRM to Follow-Up

**Trigger:** A new row appears in a Google Sheet (from a form submission on my site).

**Steps:**
1. Make watches the sheet every 15 minutes.
2. It creates a contact in Notion's CRM database with name, email, source, and timestamp.
3. It sends me a Slack message (free tier) with the lead's name and a link to the Notion page.
4. It adds the lead to a Gmail label called "New Leads" via a filter rule.

**What I learned:** The 15-minute polling interval is a free-tier limitation on Make, not a choice. For my volume (roughly eight leads a week), that lag is invisible. If you handle high-intent inbound, fifteen minutes can cost you a deal. That is the trade-off.

## Playbook 2: Invoice Reminder Sequence

**Trigger:** A status change in Airtable from "Sent" to "Overdue."

**Steps:**
1. Airtable automations (free tier allows 25 runs per month per base, which fits my client count) fire a webhook to Make.
2. Make waits 48 hours, then sends a Gmail reminder via SMTP integration.
3. If no payment flag flips to "Paid" within seven days, a second reminder fires.
4. On payment, a checkbox field flips to "Closed" and a Notion page updates to "Complete."

**The honest limitation:** Airtable's free automation runs cap means I cannot afford chatty, multi-step chains for every client. I consolidated five reminder variations into one path with conditional logic, which made the scenario harder to read but kept me under the cap.

## Playbook 3: Content Repurposing Log

**Trigger:** A new page created in a Notion database tagged "Published."

**Steps:**
1. Zapier (free tier, 100 tasks per month) creates a row in a Google Sheet tracking title, URL, publish date, and platform.
2. A second Zap, filtered to only fire on "Blog" tags, posts the URL to a Buffer queue (free tier, ten posts in queue at a time).

**Trade-off:** Buffer's free queue limit means I cannot schedule more than ten posts ahead. I batch weekly instead of monthly. The constraint actually improved my consistency, but it would frustrate anyone running a high-volume content calendar.

## Playbook 4: Expense Logging

**Trigger:** An email from a vendor with "receipt" or "invoice" in the subject line.

**Steps:**
1. A Gmail filter labels the email "Expenses."
2. Make parses the attachment, extracts the total via a regex pattern I wrote for my common vendors, and logs amount, vendor, and date into a Google Sheet.
3. I manually review the sheet weekly for ten minutes.

**What breaks:** The regex fails on vendors with inconsistent formatting. About one in six receipts needs manual entry. I accepted that failure rate because building a more robust parser would require a paid AI API, and the manual cleanup is cheaper than the subscription.

## The Maintenance Habit That Keeps It Alive

Every Friday, I spend twenty minutes in a "Automation Audit" Notion page. I check: Did any scenario error out? Are free-tier limits approaching? Did a vendor change an API? I log errors in a table with columns for scenario, error, and fix. Most fixes are re-authenticating a connection or updating a field mapping. I estimate this saves me from one catastrophic silent failure every two months.

## The Real Cost

Zero dollars in software. Real costs: roughly six hours upfront per playbook, thirty minutes of maintenance weekly, and occasional lost data when a webhook drops. If your time is worth more than the tools, paid plans are the rational choice. I stay free because my volume is low and I enjoy the tinkering. Pick based on your actual math, not ideology.

## Starter Checklist

- [ ] List your top five manual tasks with time and frequency.
- [ ] Pick one with high frequency and low variability.
- [ ] Map trigger, action, and success condition on paper before touching any tool.
- [ ] Build in a free tier. Test with ten real inputs, including two deliberately weird ones.
- [ ] Set a calendar reminder for weekly error review.
- [ ] Document the scenario name, owner (you), and last-tested date in a shared doc.

That is the whole system. Boring, specific, and it has survived long enough that I trust it. Start with one playbook, not five.
