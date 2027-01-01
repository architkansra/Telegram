# Automation side hustles

# Automation Side Hustles: What I Actually Build and Charge

I started charging for automation work after I built a script that moved form submissions from a client's website into their accounting software. The job took me four hours. I billed $600. That was the moment I stopped treating automation as a hobby and started treating it as a service.

An automation side hustle is simple: find a task a business does manually, connect the tools they already use, and charge for the time you save them. You do not need to build a SaaS product. You do not need venture funding. You need one repeatable workflow and one client who hates copying data between spreadsheets.

## The stack I use

I keep my toolbox small. Most client work comes down to four tools:

- **Make** (formerly Integromat) for visual workflows between apps
- **Zapier** for quick one-off zaps when the client already pays for it
- **Airtable** as a lightweight database when the client has no backend
- **Python** with `requests` and `BeautifulSoup` for anything the no-code tools cannot handle

I also use Google Apps Script when the client lives entirely inside Google Workspace. It is free, it runs on Google's servers, and it is easy to hand off.

## Three service models that repeat

I have sold the same three builds to different clients in different industries. The specifics change, the shape does not.

### Model 1: Lead capture to CRM or spreadsheet
A business collects leads through Typeform, Tally, or a WordPress contact form. Someone manually copies each lead into a CRM or Google Sheet. I build a workflow that captures the submission, enriches it with a lookup, and appends it to the destination.

Typical build time: 2 to 5 hours  
Typical charge: $350 to $800 flat, plus $50 to $150 per month for monitoring and minor fixes

### Model 2: Weekly report aggregation
A team pulls numbers from Shopify, Stripe, and Facebook Ads every Monday morning to paste into a slide deck. I build a scheduled scenario that pulls the data, formats it in Airtable, and emails a PDF or a link.

Typical build time: 6 to 12 hours  
Typical charge: $900 to $1,800 flat, plus optional monthly retainer

### Model 3: E-commerce order routing
An online store receives orders on one platform but fulfills them through a separate warehouse or 3PL. I build a flow that pushes new orders to the fulfillment system and sends the customer a shipping notification.

Typical build time: 8 to 15 hours  
Typical charge: $1,200 to $2,500 flat

## How I find the first client

I do not post on job boards and compete on price. I look for businesses that are already paying for software but not using it together. A local cleaning company using Jobber and QuickBooks. A creator using Gumroad and ConvertKit. A real estate agent using a lead form and a spreadsheet.

I send a short message:

> I noticed you use [Tool A] and [Tool B]. I build automations that move data between them so your team stops copying and pasting. I can show you a 10-minute demo of what that looks like for your exact setup.

If they reply, I record a Loom video walking through their current manual process and what the automated version would do. I do not give away free builds. I sell the demo, then I sell the implementation.

## A starter project you can build this weekend

Pick one manual task you or someone you know does every week. Write down every click, every copy-paste, and every file move
