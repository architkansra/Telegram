# Automation side hustles

# How I Built an Automation Side Hustle Selling Small Workflows

I started selling small automations after I got tired of manually copying data between spreadsheets. The first one I sold was a simple Zapier workflow that took new form submissions from a website and added them to a Google Sheet, then sent a Slack notification to the owner. I charged $300 for it. It took me about four hours to build and test, and the client paid within 48 hours.

Since then, I have treated automation as a service, not a product. I do not build software platforms. I find manual, repetitive tasks that business owners hate doing, and I remove the human labor from them using off-the-shelf tools.

Here is how I approach it, step by step.

## Find the right task to automate

I look for processes that meet three criteria: they happen at least once a week, they involve moving information between two or more apps, and they follow a fixed set of rules. Good examples include:

- Moving new leads from a contact form into a CRM and assigning a follow-up task
- Downloading invoices from email, extracting the total and due date, and logging them in a spreadsheet
- Posting the same content to multiple social accounts with slight formatting changes
- Syncing customer data between an e-commerce store and an accounting tool

If a task requires human judgment every time, it is not a good candidate. If it is mostly copying, pasting, and checking boxes, it is.

## The tools I actually use

I keep my stack small. Learning a new platform for every client eats up profit.

- **Make** (formerly Integromat): My main workhorse for multi-step workflows. It handles branching logic and data transformation better than simpler tools.
- **Zapier**: Good for quick, two-step integrations when a client already has it and does not want to learn Make.
- **Airtable**: Acts as a lightweight database or CRM when the client does not have one.
- **Google Sheets**: Often the input or output for small automations. I use Apps Script when I need a calculation that Make cannot handle cleanly.
- **Python with BeautifulSoup or Puppeteer**: Only for scraping or browser-based tasks that no no-code tool can reach. I keep these in a separate folder because they require more maintenance.

## How I price and package the work

I charge per project, not per hour. My typical range is $250 to $900 per automation, depending on complexity. A two-step Zapier workflow with one filter sits at the low end. A four-step Make scenario with error handling, Airtable lookups, and a custom email parser sits at the high end.

I include one round of revisions and 14 days of bug fixes. After that, I offer a monthly maintenance retainer at $50 to $150, depending on how critical the workflow is. Most clients decline the retainer, which leads to the trade-off I describe below.

## My sales process

I do not run ads. I find clients through three channels:

1. **Local business owners.** I ask what they do every Monday morning that they wish they did not. If they describe a manual workflow, I offer to record a Loom video of me building a prototype for free.
2. **Upwork.** I search for keywords like "Zapier expert," "Make automation," and "workflow automation." I attach a short screen recording showing a similar automation I have already built.
3. **Referrals.** After a project finishes, I ask the client if they know another business owner with the same pain point.

When I send a proposal, I include a numbered list of the current manual steps, the automated steps, the tools I will use, and the total price. I do not write long technical documents. Business owners buy
