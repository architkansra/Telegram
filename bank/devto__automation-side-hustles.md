# Automation side hustles

# Automating Side Hustles for Consistent Income

I built a side hustle that runs automatically, using a handful of tools and clear steps. First, I created a simple landing page with Carrd, linking it to a MailerLite form that captures email addresses. When a new address is entered, a Zapier zap triggers a Python script hosted on Replit. The script uses the Tweepy library to post a tweet that includes a short link to the landing page, then writes the email to a Google Sheet.

The Google Sheet has three columns: email address, timestamp of capture, and status. I set up a second Zapier zap that watches the sheet for rows where the status is “pending.” When it finds such a row, it sends a welcome email through MailerLite and marks the row as “sent.” This workflow repeats for each new subscriber without any manual intervention.

Numbers are concrete: the landing page receives roughly 250 new email entries each month, the tweet script posts 50 messages per run, and the welcome email sequence achieves an open rate of about 35 %. The entire setup required three initial configuration sessions, after which it runs continuously.

**Limitation and trade‑off**  
The main trade‑off is the need for periodic manual review. While the automation handles posting and email delivery, I must check the Google Sheet weekly to ensure no rows are stuck in “pending” due to API limits or rate‑limit errors. This oversight adds a small but necessary manual step that prevents the system from fully disappearing.
