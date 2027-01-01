# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks

I run my side projects on a $0 automation stack. Not a trial. Not a freemium teaser that expires after fourteen days. Zero dollars per month. The catch is that you trade money for time and setup, but once the playbooks are running, they execute without a monthly bill.

Here are the specific free tools, exact limits, and step-by-step playbooks I use.

## The free tier map

Before building anything, know the hard ceilings. These numbers change occasionally, but the relative limits have stayed stable for years.

| Tool | Free tier limit | Best for |
|------|----------------|----------|
| n8n (self-hosted) | Unlimited workflows | Complex multi-step logic |
| Make.com | 1,000 operations/month | Simple app-to-app connections |
| Zapier | 100 tasks/month | One or two-step zaps |
| Google Apps Script | 100 triggers/day, 6 minutes execution per trigger | Spreadsheet and Gmail automation |
| GitHub Actions | 2,000 minutes/month | Scheduled scripts and repo maintenance |
| IFTTT | 2–3 active applets | Single device or service triggers |

I host n8n on an Oracle Cloud Always Free ARM instance. It costs nothing as long as I stay within the compute and storage allowance. If you do not want to manage a server, Google Apps Script runs entirely in the browser and requires zero infrastructure.

## Playbook one: Form submissions to personalized email

This is the first automation I built because it replaces a paid email responder.

**Tools:** Google Forms, Google Sheets, Google Apps Script. Cost: $0.

**Steps:**

1. Create a Google Form with fields for name, email, and message.
2. Link the form to a Google Sheet so responses land in a tab called "Form Responses 1."
3. Open the sheet, click Extensions > Apps Script, and paste a trigger script that watches for new rows.
4. The script reads the newest row, pulls the name and email, and sends a Gmail message from your account.
5. Add an installable trigger: Resources > Current project's triggers > Add trigger. Set it to run on form submit.

**Concrete result:** Every time someone submits the form, they receive an email within seconds. I use this for lead magnets and workshop signups. The sheet becomes the database; the email becomes the delivery mechanism.

**Honest limitation:** Google Apps Script quotas reset daily. If you expect more than a hundred form submissions per day, this playbook will throttle or fail until the quota resets.

## Playbook two: RSS feed to email digest

I monitor several niche blogs and newsletters without visiting each site.

**Tools:** Google Apps Script, Gmail. Cost: $0.

**Steps:**

1. Write an Apps Script function that uses `UrlFetchApp.fetch()` to grab an RSS feed URL.
2. Parse the XML with `XmlService` to extract item titles, links, and publication dates.
3. Filter for items newer than the last run timestamp stored in a sheet cell or script property.
4. Compose an HTML email in GmailApp and send it to yourself.
5. Set a time-driven trigger to run every six hours.

**Concrete result:** I receive one morning email containing new posts from five sources. I scan the headlines and click through only what matters. It replaces five paid feed-reader subscriptions.

## Playbook three: Scheduled database backup to GitHub

For small projects with a database, I automate nightly dumps and push them to a private repository.

**Tools:** GitHub Actions, a small shell script, Git. Cost: $0 (within the 2,000 free minutes).

**Steps:**

1. Create
