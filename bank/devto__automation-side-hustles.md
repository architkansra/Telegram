# Automation side hustles

# I Sell Automated Lead Routing as a Side Hustle

I started selling automation setups because I was tired of trading hours for dollars on freelance platforms. Instead of writing articles or designing graphics, I build one boring workflow once and charge a setup fee plus a monthly retainer to keep it running.

The specific service I sell is lead routing. A small business has a contact form on their website. Right now, someone manually opens each submission, copies the details into a spreadsheet, and emails the right salesperson. I replace that with an automated system that captures the form, qualifies the lead, and delivers it to the correct person without human intervention.

Here is the exact stack I use:

- Typeform for the intake form
- Make.com for the workflow logic
- Airtable as the lead database
- Gmail for outgoing notifications
- Slack for instant alerts to the sales team

The workflow looks like this. When someone submits the Typeform, Make.com receives the payload via webhook. It checks the "budget" and "service type" fields. If the budget is above $5,000 and the service is SEO, the record goes to Airtable under the "Enterprise" view, and Make.com sends an email through Gmail to the senior account manager. It also posts a message to a dedicated Slack channel. If the lead is smaller, it routes to a junior salesperson instead. The entire scenario takes about four hours to build and test.

My pricing is straightforward. I charge $350 to $500 for the initial setup, depending on how many routing rules are involved. Then I charge $75 per month for maintenance and monitoring. I currently manage four clients on this model, which brings in about $300 in recurring revenue each month plus occasional setup fees for new clients. I spend roughly five hours per month total across all four accounts, mostly checking that emails are delivering and that no records are stuck in the error queue.

Finding clients is the part that takes the most time. I do not run ads. I look for businesses with contact forms that clearly have no automation behind them—I submit the form and see if a human replies within an hour. If the reply is slow or clearly manual, I send a Loom video showing their current submission and a screen recording of how the automation would handle it. I close about one in ten cold outreach attempts.

One honest limitation: automations break. A client changes a field name in their form, Typeform updates its API, or Gmail changes a sending limit, and the scenario stops. I do not charge for emergency fixes unless the client is on a higher-tier retainer, so I sometimes spend two unpaid hours fixing something that earns me $75 that month. I budget for this by pricing the initial setup high enough to absorb a few hours of future maintenance.

If you want to start, pick one repetitive task you see small businesses doing manually. Build it for free for one friend or local business to use as a case study. Record a video of it working. Then sell the same setup to the next ten businesses with the same problem. The code does not care when you read this; the logic works the same in any year.
