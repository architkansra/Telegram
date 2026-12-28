# Automation side hustles

# I Run Three Small Automation Side Hustles. Here's What Actually Makes Money

I built my first automation side hustle because I was tired of manually copying data from Typeform submissions into a Google Sheet every Monday morning. It took forty minutes, and I kept forgetting to do it until Tuesday. I connected Typeform to Google Sheets with a five-minute Zap, then spent an hour showing the client how it worked. They paid me $300 for the setup and $50 a month to keep it running. That was the moment I realized people will pay for the removal of boring manual work, not just for the software itself.

I now run three small automation side hustles. Together they bring in roughly $1,200 per month, and after the initial build, maintenance takes about six hours a month total. Here is how they work, what I charge, and where the friction actually lives.

## Hustle one: Lead intake and follow-up

A local cleaning service was receiving inquiries through a website form and manually emailing each lead to confirm availability. I set up a chain: form submission triggers a row in Google Sheets, which triggers a Gmail draft to the client with the lead details, and a Slack notification to the owner so nothing sits unread overnight.

Tools: Typeform, Google Sheets, Zapier, Gmail, Slack.

Pricing: $350 setup, $60 per month retainer.

The client saves about five hours a week. I spend roughly thirty minutes a month checking that the Zap hasn't errored out.

## Hustle two: Invoice reminders

A freelance designer was forgetting to follow up on unpaid invoices. I connected Stripe to Airtable, then used Make to watch for invoices older than fourteen days with no payment. When one hits that threshold, Make creates a Gmail draft with a polite reminder. The designer reviews and sends it manually, which keeps a human in the loop while removing the tracking burden.

Tools: Stripe, Airtable, Make, Gmail.

Pricing: $500 flat setup, no monthly retainer. I offered one month of free support, then handed it over.

This was a one-time payment, but it took under four hours to build and test.

## Hustle three: Content cross-posting

A consultant publishes a blog post once a week and wanted it shared on Twitter and LinkedIn without logging into both platforms. I set up an RSS feed trigger in Make that watches the blog's XML feed. When a new item appears, Make formats the text and posts to both social accounts with a slight delay between them so the posts don't look identical.

Tools: WordPress RSS, Make, Twitter API, LinkedIn API.

Pricing: $250 setup, $75 per month.

The monthly fee covers monitoring and occasional reconnection when social media API tokens expire.

## How I find clients

I do not advertise. I look for small service businesses—cleaners, designers, bookkeepers, consultants—and ask one question: "What is the most repetitive computer task you do every week?" If the answer involves copying data between two apps or checking the same dashboard for changes, there is an automation there.

I start with a free fifteen-minute screen share. I watch them do the task once, then I quote a setup fee and a monthly maintenance fee. I never build anything before the setup fee is paid.

## The honest limitation

Automations break when APIs change, when a client renames a column in their spreadsheet, or when a third-party service updates its authentication flow. You are on the hook for fixes, even if the issue is outside your code. The monthly retainer is not profit; it is insurance for your future self. If you hate troubleshooting other people's broken workflows at odd hours, this side hustle will wear you out faster than the manual work
