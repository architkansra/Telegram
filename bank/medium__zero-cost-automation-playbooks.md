# Zero-cost automation playbooks

# How I Run My Service Business on $0 Automation Tools

I started automating my work because I was tired of copying the same client details from an email into a spreadsheet, then into an invoice, then into a follow-up reminder. I had no budget for software, so I built everything using free tiers and open tools. It has been running for over a year without me entering a credit card number.

Here is the exact stack and the three playbooks I use.

## The rule I followed

Only free tiers. No paid upgrades. No "free trial that converts automatically." If a tool required payment to unlock the core automation, I skipped it.

My current monthly cost is $0. The trade-off is that every tool has a hard ceiling on tasks, subscribers, or operations, so I keep each workflow small and intentional.

## Playbook 1: Client intake to invoice draft

This is the workflow that saved me the most time. When someone fills out my intake form, I want their details in a spreadsheet and an invoice draft waiting in my document folder.

**Tools:** Google Forms, Google Sheets, Make.com (free tier), Gmail, Google Docs.

**Steps:**
1. Create a Google Form with fields for name, email, service type, and project date.
2. Connect the form to a Google Sheet so every submission lands in a row.
3. In Make, create a scenario that watches the sheet for new rows.
4. Map the row data into a Google Docs invoice template.
5. Have Make email me a link to the generated draft so I can review and send it.

**Time spent:** About 45 minutes to set up.  
**Time saved:** Roughly 20 minutes per new client.

## Playbook 2: Content distribution without logging in five times

I write one piece of long-form content and want it shared across my social channels without manually posting to each one.

**Tools:** An RSS feed from my blog, Zapier (free tier), Buffer (free tier).

**Steps:**
1. Set up a Zapier trigger that watches my blog's RSS feed for new items.
2. Add an action that creates a Buffer post with the article title and link.
3. Connect Buffer to Twitter and LinkedIn.
4. Schedule the posts to go out at the same time each week.

**Limits to know:** Zapier's free plan allows 100 tasks per month. Buffer's free plan allows three social channels and ten scheduled posts at a time. I stay under both by only automating my primary blog feed.

## Playbook 3: Follow-up sequence for new leads

When a lead enters my spreadsheet, I want to send a welcome email immediately, then a check-in email three days later.

**Tools:** Google Sheets, Make.com, MailerLite (free tier).

**Steps:**
1. Add new leads to a Google Sheet with columns for email address, name, and date added.
2. Make watches the sheet and adds the lead to a MailerLite group.
3. MailerLite sends the first email immediately upon group entry.
4. A second Make scenario checks the sheet for leads older than three days who have not replied, then triggers the second email.

**Numbers:** My free MailerLite account supports up to 1,000 subscribers and 12,000 emails per month, which covers my current lead volume.

## The honest limitation

Free tiers force simplicity. You cannot build complex branching logic—like "if the client selected Option A, send this contract; if Option B, send that one"—without hitting operation limits quickly. I have had to simplify several workflows into linear steps because the free plans do not support advanced conditional routing. I also spend about one hour every quarter checking that the free API connections still work, since free-tier integrations are sometimes the first to break when a platform updates its terms.
