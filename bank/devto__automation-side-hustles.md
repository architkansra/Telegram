# Automation side hustles

# Automation Side Hustles: What I Actually Build and Charge For

I started selling small automations after I spent a Friday afternoon manually copying form submissions into a spreadsheet for a client who paid me $50 an hour. It took me ninety minutes of copy-pasting. I realized I could have built a workflow that did it in ten seconds, charged the same $50, and kept the rest of my weekend. That was the shift: stop trading hours for dollars on repetitive tasks and start selling the outcome instead.

Here is how I actually run automation side hustles, the tools I use, and what I charge.

## The kind of automation people actually pay for

Small businesses do not need AI agents or enterprise RPA. They need the boring stuff fixed: moving data from one app to another, sending reminders, posting the same update in three places, and cleaning up messy exports. The willingness to pay is high because the alternative is a virtual assistant or an employee doing mindless work at $20 to $30 per hour.

The automations I build usually fall into three categories:

- **Lead intake:** A website form or landing page submission gets logged in a spreadsheet, added to a CRM, and triggers a welcome email plus a Slack notification.
- **Content distribution:** A new blog post or video gets reformatted and posted to social accounts with a slight delay between platforms.
- **Reporting:** Data from Stripe, Shopify, or Google Ads gets pulled into a dashboard or emailed as a PDF every Monday.

## A real example: client intake

One of my first paying automation clients was a local marketing agency. They used Typeform for new client onboarding, but someone had to manually enter each submission into Airtable, create a folder in Google Drive, and send a Slack alert to the account manager.

I built a Make scenario that watches the Typeform responses. When a new submission arrives, it:

1. Creates a record in Airtable with the client details.
2. Creates a Google Drive folder named after the client.
3. Sends a formatted message to a Slack channel.
4. Sends a Gmail template to the client with next steps.

The whole scenario runs in under five seconds. I charged a $600 setup fee and $120 per month for maintenance and monitoring. The client saves roughly six hours per week, which they used to bill client work instead.

## A real example: content reposting

Another side hustle involved a creator who published long-form articles on their website and wanted them shared on Twitter, LinkedIn, and a newsletter without manual copying.

I set up an RSS trigger in Make. When a new post appears on their site:

1. The scenario grabs the title, URL, and featured image.
2. It drafts three platform-specific versions of the post.
3. It posts to Twitter and LinkedIn via their APIs.
4. It adds the item to a MailerLite draft newsletter.

I charged $450 to build it and $90 per month to keep the connections alive. The creator spends about ten minutes per week reviewing drafts instead of an hour copying links.

## How I price this work

I use a two-part pricing model: a setup fee plus a monthly retainer.

- **Setup fee:** $400 to $1,200 depending on the number of apps and the complexity of the logic.
- **Monthly retainer:** $75 to $200 per automation for monitoring, fixing broken connections, and minor tweaks.

Most of my side-hustle clients pay between $150 and $300 per month in retainers once the initial build is done. That is recurring revenue for work that mostly runs itself.

## The stack I use

I keep the toolbox small so I do not spend all my time learning new platforms:

- **Make** (
