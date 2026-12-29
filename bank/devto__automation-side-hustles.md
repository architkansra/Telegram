# Automation side hustles

# How I Run an Automation Side Hustle Alongside a Full-Time Job

I started charging for automation work after I built a script that copied new web-form entries into a Google Sheet and pinged a Slack channel. The client paid me $300 for a build that took me an afternoon and now runs itself while I sleep. That was the moment I realized small businesses will pay to remove repetitive manual work, even if the technical setup is simple.

An automation side hustle means building small workflows that move data between tools so a business owner stops doing it by hand. You do not need to be a software engineer. You need to understand how apps talk to each other and where a human is currently copying and pasting.

## The stack I actually use

I keep my toolbox small. Learning ten platforms is a trap; mastering three is profitable.

- **Make.com** (formerly Integromat): My main workflow builder. It handles webhooks, data transformation, and multi-step logic better than most alternatives for complex sequences.
- **Zapier**: I use it when a client already pays for it or when I need a dead-simple two-step integration and do not want to debug Make.
- **Airtable**: Acts as a lightweight database for clients who outgrew spreadsheets but do not want SQL.
- **Google Apps Script**: Free, lives inside Google Workspace, and ideal for sheet-based automations that need custom logic.
- **Python with Selenium or BeautifulSoup**: Reserved for scraping or browser-based tasks when no API exists.
- **Tally or Typeform**: Intake forms that trigger the automations.

## A concrete example: lead intake automation

One of my repeat clients runs a local service business. They were getting inquiries through a website form, manually copying the details into a spreadsheet, emailing the lead, and posting a note in their team chat. I replaced that with a five-step workflow:

1. A visitor submits the Tally form.
2. Tally sends a webhook to Make.
3. Make creates a record in Airtable with the lead name, service type, and contact info.
4. Make sends a Slack message to the sales channel with a link to the Airtable record.
5. Make sends a confirmation email through Gmail using a template.

Setup fee: $900. Monthly maintenance retainer: $150. I spend about two hours a month checking logs and fixing broken connections when the client changes a form field.

## Pricing and finding work

I bill builds as flat projects and ongoing work as retainers. My current range is:

- Simple two-app automation: $400–$800
- Multi-step workflow with Airtable and conditional logic: $900–$2,200
- Monthly retainer for monitoring and fixes: $100–$300 per client

I usually carry three to four retainers at a time, which brings in predictable baseline revenue. The rest comes from one-off builds.

For clients, I look at service businesses that still use email and spreadsheets to run operations: property managers, cleaning companies, boutique agencies, and trades. I do not pitch "automation." I pitch outcomes. "I can stop you from manually entering leads every morning" lands better than "I can build a Make scenario."

I find work through Upwork, direct email to local businesses, and referrals. One good client usually knows three others with the same messy process.

## The honest limitation

Automation is not passive income. It is maintenance income. APIs change, passwords expire, and a client will eventually add a required field to their form that breaks your webhook. When a workflow fails at night, the alert goes to me, not to a support team. I either build that support burden into my retainer price or I lose sleep fixing it.
