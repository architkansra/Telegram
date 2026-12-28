# Automation side hustles

# Automation Side Hustles: What Actually Works When You're Already Working Full Time

I sell small automations to local businesses. Not AI agents or complex enterprise workflows—just boring, repetitive tasks that someone is currently doing by hand. I do this on evenings and weekends, and it brings in more than my monthly car payment.

Here is how I do it, what I charge, and where it breaks down.

## The offer I actually sell

Most small business owners do not want to learn Make or Zapier. They want a problem gone. I frame everything as an outcome: "Leads from your contact form go straight into your spreadsheet," or "New property listings appear in your CRM without you copying and pasting."

The specific automation I have sold most often is a lead-capture pipeline. A business gets inquiries through a website form, Facebook Messenger, or email. Someone on their team manually copies the name, phone number, and address into a Google Sheet or Airtable. Then they send a follow-up text.

I replace that manual copy-paste with a scenario that:

1. Watches the source (webhook, RSS feed, or email inbox)
2. Parses the name, phone, and address
3. Creates a row in Airtable or Google Sheets
4. Sends a Slack or SMS alert to the owner

## Tools I use

- **Make.com** for most workflows. It handles multi-step logic better than Zapier for my use cases, and the free tier is enough to build and demo before the client pays.
- **Airtable** as a lightweight database when the client does not have a CRM.
- **Google Sheets** when the client already lives in spreadsheets and refuses to learn anything new.
- **Python with BeautifulSoup** for the occasional website scrape when there is no API and no reliable RSS feed.
- **Loom** for handoff videos. I record a 5-minute walkthrough so the client can see exactly where the data lands.

I do not build custom software. I connect tools the client already pays for, or free tools they can keep using after I am gone.

## A real example

A landscaping company was receiving 15 to 20 inquiries a week through Facebook Messenger. The owner was opening each conversation, copying the details, and pasting them into a sheet. He estimated it took him 45 minutes every morning.

I built a Make scenario that monitors the page, pulls the message text, extracts the phone number with a regex pattern, and adds a row to Airtable. It also sends a Slack message to his phone.

Build time: about 6 hours across two evenings.  
Charge: $500 setup.  
Optional ongoing fee: $50 per month for monitoring and minor fixes. He declined the monthly fee, which was fine.

I have done similar setups for a real estate agent (new listings into a CRM) and a boutique gym (trial sign-ups into a welcome email sequence). Those went for $800 and $400 respectively.

## How I find clients

I do not run ads. I look for businesses with a visible manual process and send a short, specific message.

Example outreach:

> Hi [Name], I noticed you're copying new inquiry details from your website into a spreadsheet by hand. I built a small automation that does that automatically and sends you a Slack alert. I can have it running for you this week. No long-term contract.

I charge per project, not per hour. If a setup takes me four hours or ten hours, the price is the same because I am selling the result, not my time.

I cap myself at three active clients at once. Any more, and the support requests start eating my weekends.

## The honest limitation

Automations break when the other side changes. If a client updates their website form, changes their
