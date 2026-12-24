# Automation side hustles

# How I Built a Side Hustle Selling Small Automations

I stopped trading hours for freelance writing when I realized the same client was paying me $50 every Monday to copy-paste leads from a Typeform into a Google Sheet. It took me fifteen minutes. I built a two-step connection between Typeform and Google Sheets in Make, charged them $300 to set it up, and never copied another lead by hand. That was the first automation I sold. Since then, I have sold more than twenty small automations to e-commerce owners, real estate agents, and newsletter operators. Most took under ten hours to build.

Here is how the work actually looks, what I charge, and where it breaks down.

## What counts as an automation side hustle

An automation side hustle is finding a task a business does manually every day or week, then building a system that does it without them. You are not building a SaaS platform. You are connecting tools they already use so information moves between them without human hands.

The stack I use most often:

- **Make** for visual workflows between apps
- **Zapier** when the client needs something dead simple and is willing to pay a higher monthly fee
- **Airtable** or **Google Sheets** as a lightweight database
- **Python** with BeautifulSoup or Selenium for scraping when no native integration exists
- **Gmail API** and **Slack API** for notifications

## Three automations I actually sold

### Lead capture to CRM
A boutique marketing agency was manually moving new intake form submissions into Airtable and then pinging the account manager in Slack.

Build: Typeform → Make → Airtable → Slack  
Time to build: 4 hours  
Price: $350 flat  
Monthly maintenance: $0

### Invoice follow-up
A freelance designer wanted an email sent three days after an invoice went unpaid, and another email seven days after.

Build: Stripe → Make → Gmail  
Time to build: 3 hours  
Price: $200 flat, plus $50 per month for monitoring  
Monthly maintenance: 15 minutes

### Comment scraper to email list
A creator wanted everyone who commented on a specific Instagram post added to a Mailchimp audience.

Build: Python script → Mailchimp API  
Time to build: 8 hours  
Price: $800 flat  
Monthly maintenance: $100 per month because Instagram changes its endpoints and the script breaks

## How I price it

I charge two ways: a flat build fee and an optional monthly retainer.

- **Build fee:** $250 to $800, depending on how many apps are involved and whether custom code is required.
- **Retainer:** $50 to $200 per month. This covers fixing broken connections when an app updates its API, adding new steps, and basic support.

If a client refuses a retainer, I write a handover document and record a Loom video showing them how to turn the scenario off and on. I still get emergency emails, but far fewer.

## Finding clients without running ads

I do not run Facebook ads. I look for people already complaining about manual work.

1. Search niche subreddits and Facebook groups for phrases like "copy paste," "every Monday," "manually export," and "how do I move data from."
2. Reply with a specific observation, not a pitch. Example: "I built something similar for a real estate agent that moved Zillow leads into a Google Sheet automatically. Happy to share the setup if it would save you time."
3. Offer a 15-minute screen share where you watch them do the task once. If it is repetitive and rule-based, you can automate it.
4. Quote a
