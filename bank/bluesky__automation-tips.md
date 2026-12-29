# Automation tips

# 3 Automation Shortcuts That Actually Saved Me Hours Last Quarter

I used to spend roughly 6 hours every week on tasks that were basically copy-paste with minor variations. Invoices, status updates, file organization, invoice reminders. The kind of work that feels like productivity but isn't. Here are three specific automations that stuck and what they cost me to set up.

**1. Auto-sorting downloads into folders by file type**

I save maybe 40 files a week to my Downloads folder. Sorting them manually was a small annoyance that added up. I wrote a simple shell script that runs every night at 11 PM via cron:

```
find ~/Downloads -maxdepth 1 -type f -name "*.pdf" -exec mv {} ~/Documents/PDFs/ \;
find ~/Downloads -maxdepth 1 -type f \( -name "*.jpg" -o -name "*.png" \) -exec mv {} ~/Pictures/ \;
```

Setup time: 15 minutes. Maintenance: zero so far. The only catch is that it occasionally moves a file I wanted to keep in Downloads temporarily, so I learned to name those files with a "keep-" prefix and exclude that pattern.

**2. Templated email replies for the same 4 questions**

I tracked my sent folder for two weeks and found I answered the same four questions repeatedly: pricing, turnaround time, availability, and "can you send that file again." I built four email templates in Gmail's built-in template feature (Settings > Advanced > Templates, free, no add-ons). Each template has placeholder brackets like [Client Name] and [Project]. Replying now takes 30 seconds instead of 3 minutes.

Setup time: 20 minutes including writing the templates. Maintenance: I review them every few months to keep tone current.

**3. A Zapier zap that turns a specific email into a Trello card**

When a client emails with "new project" in the subject line, Zapier extracts the email body and creates a Trello card in my "Incoming Projects" list with the subject as the card title. The zap has run about 200 times without intervention.

Cost: $19.99/month for Zapier Starter. That's the honest trade-off. Free tier covers 100 tasks/month, which I exceeded within the first month. I justified it because it replaced roughly 2 hours of manual data entry monthly.

The limitation nobody mentions: automation breaks silently. The Zapier zap failed for three days last month because Trello changed their API auth. I only noticed when a client asked why their project wasn't in my pipeline. I now have a calendar reminder every two weeks to spot-check each automation's last-run timestamp.

Start with one. Pick the task you hate most, not the one that sounds coolest to automate. The boring ones save the most time.
