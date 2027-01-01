# Zero-cost automation

# Zero-Cost Automation

I automate repetitive tasks without spending a cent by combining free cloud scripts with simple triggers.  

First, I identify a task that repeats often, such as checking a Google Sheet for new entries and sending a notification.  

Next, I create a Google Apps Script that runs on a time‑driven trigger every five minutes. The script reads the sheet, looks for rows where a status column equals “pending”, and uses the built‑in Gmail service to send an email to my address.  

To keep the script free, I host it in Google’s cloud environment, which imposes no charge for the modest execution time it consumes.  

I also set up an IFTTT applet that watches the same sheet for changes via the Google Sheets service. When a new row appears, the applet fires a webhook that calls a simple Node.js script on a free Heroku instance. The script posts a message to a Slack channel, giving me an instant visual cue.  

The steps I follow are:

1. Open Google Sheets and add a “status” column.  
2. Create a new Google Apps Script project, paste the code that scans the sheet and sends email, then save.  
3. In the script editor, click “Triggers”, add a time‑driven trigger set to “Every 5 minutes”, and grant the required permissions.  
4. In IFTTT, create an applet: “If new row in Google Sheets (status = pending) then Make a web request” to the Heroku URL.  
5. Deploy the Node.js script on Heroku’s free tier; it listens for the webhook and posts to Slack.  

All the services I use — Google Sheets, Google Apps Script, IFTTT, and Heroku’s free tier — are free to use within their standard limits.  

The main limitation I face is the execution ceiling of the free Google Apps Script plan: it allows only a limited number of runs per day. When I exceed that threshold, the script stops until the next day, so I must monitor the run count and occasionally adjust the trigger interval. This trade‑off means I cannot guarantee uninterrupted automation without either upgrading to a paid plan or manually re‑enabling the script after a day.  

By sticking to these free tools and clear steps, I keep my workflow fully automated without any ongoing cost.
