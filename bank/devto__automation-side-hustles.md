# Automation side hustles

# How I Run a $1,200/Month Automation Side Hustle

I first sold an automation workflow for $300. It took me four hours to build and two days to find the buyer. That was the moment I realized people will pay to remove repetitive manual work from their day, even when the underlying technology is simple.

I run this side hustle alongside a full-time job. I do not scrape data at scale, build custom SaaS products, or manage a team. I connect tools that small businesses already pay for so information moves between them without human copy-paste.

## The stack I use

My primary tool is Make.com. I prefer it over Zapier for multi-step logic because the visual scenario builder makes it easier to show a client exactly where data is going. I use Airtable as a lightweight database when the client needs a view they can edit themselves. For document parsing, I rely on PDF.co or native Make modules. When a website has no API and I need to extract public data, I write a small Puppeteer script in Node.js, but I only do that as a last resort because scrapers break.

For communication, I use Gmail and Slack modules to send notifications. For payments, I use Stripe invoices. That is the entire stack. I do not recommend buying a dozen tools before you have a paying client.

## A concrete example: invoice reconciliation

One of my recurring clients runs a small e-commerce shop. Every week, suppliers emailed PDF invoices. The owner downloaded each one, opened it, typed the total and invoice number into QuickBooks, and marked the email as read. It took about five hours a week.

I built a workflow that:
1. Watches a Gmail label for new emails with PDF attachments.
2. Sends the attachment to a PDF parser to extract invoice number, vendor name, and total amount.
3. Creates a record in Airtable for approval.
4. Pushes approved records to QuickBooks via their API.
5. Sends a Slack message to the owner when something needs manual review.

I charged $600 for the initial build and $120 per month for maintenance. The client saves roughly four hours weekly. I spend about one hour per month on this client after the setup was stable.

## Another example: content distribution

A freelance writer wanted every new blog post pushed to Twitter, LinkedIn, and a newsletter draft without logging into three platforms. I connected their RSS feed to Make, which triggered posts to Buffer for social scheduling and created a draft in ConvertKit. I charged $350 setup plus $75 monthly. That workflow took six hours to build and test.

## How I find work

I do not rely on a single channel. I respond to Upwork posts tagged with Make, Zapier, or Airtable. I also message agencies that build websites but do not offer automation retainers. A simple pitch works best: "I noticed your clients manually move data between [Tool A] and [Tool B]. I build workflows that handle that automatically, usually within a week."

I keep my rates visible. Setup projects range from $250 to $1,000 depending on complexity. Monthly maintenance is typically 15 to 20 percent of the setup fee. With three active clients, I bring in roughly $1,200 monthly for six to eight hours of work.

## My step-by-step process

1. **Pick one repetitive task.** It must have a clear trigger, a clear action, and a measurable time cost. If the client cannot explain the workflow in three sentences, it is too complex to start.
2. **Map it on paper first.** I draw the steps in a notebook before opening any software. This prevents me from building logic that does not match the real process.
3. **Build in Make.** I
