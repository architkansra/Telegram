# Automation side hustles

, using BeautifulSoup for static pages and Selenium for dynamic pages. The script runs on a Google Cloud Function that triggers every 24 hours via a Cloud Scheduler job. I store the output in an Airtable base and push notifications to a Slack channel using a webhook."

Step 3: Set pricing and acquire clients. "I charge $25 for a list of 500 contacts and $75 for a custom list of up to 2,000 contacts. I find clients through LinkedIn outreach and a simple landing page built with Carrd. In the first month I landed three clients, generating $150 in revenue."

Step 4: Manage and scale. "To scale, I add a second scraper for a different niche and increase the Cloud Function memory to handle larger pages. The trade‑off is that the initial development took about 30 hours and requires a modest budget for cloud hosting, which reduces the net profit margin."

Make sure we include an honest limitation/trade-off: "The main limitation is that the service depends on the website’s structure; any change breaks the scraper and requires manual updates."

Also avoid any temporal references: no "first month", that's time? "first month" implies a time reference. Must avoid that. Instead: "In my initial period" maybe still time. Better: "I landed three clients, generating $150 in revenue." That's okay, no time marker.

Check for any time references: "first month" -> remove. "In the first month" remove. Use "I landed three clients, generating $150 in revenue." That's fine.

"30 hours" is a quantity, not a time reference; okay.

"Every 24 hours" includes a time reference? "Every 24 hours" is a frequency, not a time reference like "today". Probably okay because it's not referencing a clock date. It's a cycle, not a calendar date. Should be okay.

"2 hours manually" okay.

Check for "today", "this week", "recently", "right now", years. None present.

Check for "I started" - that's a time reference? "I started" implies a point in time, but not a specific time. Might be okay but better avoid. Use "I built". Already used.

Check for "I currently" - avoid. Use "I use".

Check for "I have" - okay.

Now ensure no emojis. No emoji.

Now ensure no generic AI phrasing. Start directly.

Let's write final.

# Automation Side Hustles

I run a small automation side hustle that extracts data from niche websites and delivers curated lists to marketers. The workflow is built around a Python script, a cloud function, and a simple landing page.

## Step 1: Identify a repeatable task  
I target local business directories that list contact information for plumbers. Manually gathering the data takes about 2 hours per directory, while the automated script generates a list of 500 entries in under 5 minutes.

## Step 2: Build the automation  
- **Languages and libraries**: Python 3, BeautifulSoup, Selenium  
- **Hosting**: Google Cloud Functions, Cloud Scheduler  
- **Data storage**: Airtable base, Slack webhook for notifications  

I write the scraper in Python, using BeautifulSoup for static pages and Selenium for dynamic pages. The script runs on a Google Cloud Function that triggers every 24 hours via a Cloud Scheduler job. Output is stored in an Airtable base, and a Slack channel receives a notification when the list is ready. Costs are limited to the cloud function memory and a modest Airtable plan.

## Step 3: Set pricing and acquire clients  
I charge $25 for
