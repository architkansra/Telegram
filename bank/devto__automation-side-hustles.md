# Automation side hustles

# Building Repeatable Automation Side Hustles That Actually Pay

My first automation client paid me $400 to move form submissions from their website into a Google Sheet and send a Slack notification. It took me six hours to build and two hours to explain. That was four years ago, and I have since turned that same pattern into a side hustle that consistently brings in between $1,000 and $2,000 per month on top of a full-time job.

I do not sell "AI automation" or "digital transformation." I sell one thing: removing manual data movement between tools a business already uses. The work is boring, repeatable, and easy to price.

## The offer I actually sell

Most small businesses have a process that looks like this: someone fills out a form, an employee copies the information into a spreadsheet, then copies it again into an invoicing tool, then messages a teammate on Slack. I replace that chain with a scenario that runs itself.

My standard stack is:

- **Make.com** for the workflow logic. It is visual, which means clients can open the scenario and see what is happening without reading code.
- **Airtable** as the backend database. Clients can add, edit, or delete records without breaking the automation.
- **Google Sheets** for clients who refuse to learn a new tool. It is less robust than Airtable, but it works.
- **Gmail, Slack, and Typeform/Tally** as the most common triggers and destinations.
- **Python with Selenium or BeautifulSoup** only when a website has no API and I need to scrape data. I avoid this whenever possible because scrapers break when a site changes its layout.

Pricing is simple. I charge a setup fee of $300 to $800 depending on the number of steps, plus a monthly maintenance fee of $50 to $150. The maintenance fee covers monitoring, fixing broken connections, and minor tweaks. Without that recurring piece, the side hustle becomes a treadmill of one-off projects.

## A real workflow I have built

Here is a concrete example of a scenario I have sold more than once:

1. A new submission arrives in a Tally form.
2. Make.com checks if the email address already exists in an Airtable base.
3. If the email is new, Make creates a record in Airtable, sends a message to a private Slack channel, and generates a draft invoice in QuickBooks Online.
4. If the email already exists, Make updates the existing record and sends a different Slack message.
5. The client receives a Gmail confirmation that the lead was logged.

Building this takes about three hours if I use a template I already have. I charge $500 for setup and $75 per month for maintenance. The client saves roughly five hours of manual work per week, which makes the math easy for them to accept.

## How I find clients

I do not run ads or post on social media. I use two channels that have worked consistently:

**Local outreach.** I look for businesses with websites that have contact forms but no obvious CRM. I record a two-minute Loom video showing their current form submission going into an inbox, then show a screen recording of what the automated version would look like. I send the video with a short email that includes a fixed price and a timeline. One in ten recipients replies, and about half of those become paying clients.

**Upwork.** I search for keywords like "Zapier," "Make.com," "Airtable," and "workflow automation." I avoid jobs that ask for "AI-powered everything" because those clients usually want magic for $50. I bid on jobs with clear inputs and outputs, attach a screenshot of a similar Make scenario I have built, and quote a setup fee plus monthly maintenance. My win rate is roughly
