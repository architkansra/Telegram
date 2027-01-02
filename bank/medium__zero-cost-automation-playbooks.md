# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: Four Systems I Built Without Paying for Software

I used to copy-paste form submissions into a spreadsheet every Monday morning. It took twenty minutes, and I always forgot one row. After the third time a client asked about a missing entry, I wrote a fifteen-line script that did the work in three seconds. That was my first zero-cost automation, and it changed how I think about repetitive work.

The rule I follow now is simple: if a task repeats more than twice a week and follows a predictable pattern, it should not require my hands. The tools to handle it are already free. You do not need a paid subscription to start automating.

Here are four playbooks I have run personally, with the exact steps and tools I used.

## Playbook 1: The Invoice Tracker

**Tools:** Google Forms, Google Sheets, Google Apps Script  
**Time to build:** 15 minutes  
**Monthly time saved:** 90 minutes

I created a Google Form where clients submit payment confirmations. Responses land in a linked Google Sheet. Then I opened the Apps Script editor inside the sheet and added a trigger that runs whenever a new form response arrives. The script checks the payment status column, and if it says "Paid," it sends a confirmation email to the client and moves the row to a separate archive tab.

The code lives entirely in Google’s ecosystem, so there is nothing to install and no server to maintain. The only cost is the time it took to write the script.

## Playbook 2: The Content Distributor

**Tools:** IFTTT, RSS feed, social media accounts  
**Time to build:** 10 minutes  
**Monthly time saved:** 60 minutes

Whenever I publish a new article, I want it shared on two social platforms without logging into each one separately. I connected my blog’s RSS feed to IFTTT and created two applets: one that posts the title and link to Twitter, and another that posts the same to LinkedIn.

The setup requires no code. I authorized each platform once, selected “New feed item” as the trigger, and chose “Create post” as the action. Now a single publication pushes to both channels automatically.

## Playbook 3: The File Sorter

**Tools:** Google Drive, Google Apps Script  
**Time to build:** 20 minutes  
**Monthly time saved:** 45 minutes

Downloads tend to pile up in one Drive folder. I wrote a script that scans a specific folder every hour, looks at each filename, and moves PDFs containing the word “invoice” into an Invoices subfolder, and CSVs containing “report” into a Reports subfolder.

The script runs on a time-driven trigger. It does not require a paid workspace, and it keeps the main folder clean without manual dragging and dropping.

## Playbook 4: The Lead Notifier

**Tools:** Typeform (free tier), Zapier free tier, Gmail  
**Time to build:** 12 minutes  
**Monthly time saved:** 30 minutes

When someone fills out a contact form on my site, I want to know immediately. I connected Typeform to Zapier’s no-cost tier and set up a zap: new form entry triggers an email to my inbox with the lead’s name, email, and message.

The free tier limits the number of tasks per month, which is enough for low-volume lead flow. If volume grows, the system still works; it just hits the cap and waits until the next billing cycle, at which point I decide whether the volume justifies a paid plan or whether I should move the logic to a self-hosted tool.

## The Honest Limitation

Zero-cost automation shifts the burden from money to maintenance. Free tools change their limits, break connections, or deprecate features
