# Automation side hustles

# How I Built an Automation Side Hustle That Pays My Rent

I started selling automations after I built one for my own freelance business and realized other people hated the same manual work I did. The first one scraped pricing from competitor websites and dumped it into a Google Sheet every Monday. I charged $350 for it. It took me six hours to build. That was the moment I stopped trading hours for writing and started trading hours for systems.

Here is how the side hustle actually works.

## The Stack I Use

I keep the toolbox small. More tools mean more things to break.

- **Make.com** for multi-step workflows that need logic, filters, and error handling.
- **Zapier** only for simple one-to-one connections where speed matters more than cost.
- **Airtable** as a lightweight database when the client needs to view and edit records.
- **Python with BeautifulSoup** for scraping targets that block no-code tools.
- **Puppeteer** for sites that require login sessions or JavaScript rendering.

My monthly tool spend stays under $90. Everything else is profit.

## The Three Automations That Sell

Most of my revenue comes from repeatable patterns, not custom inventions.

**1. Lead enrichment**
A client exports a list of prospects from LinkedIn Sales Navigator into a CSV. My automation cleans the names, finds company domains through Clearbit, checks if the domain is still active, and writes the results back to Airtable. I charge $600 to build it and $150 per month to keep it running.

**2. Invoice chasing**
When a payment is marked overdue in QuickBooks, the automation pulls the client contact, drafts a polite follow-up email in Gmail, and adds a task to Trello for the owner to review before sending. I charge $800 for setup.

**3. Content cross-posting**
A client publishes a blog post. The automation extracts the headline and featured image, then creates native posts on Twitter, LinkedIn, and a Facebook page with platform-specific formatting. I charge $450 to build it.

## How I Find Work

I do not run ads. I write short breakdowns on LinkedIn showing a manual process on the left and the automated version on the right. I include one number: hours saved per week. When a business owner sees they can reclaim five hours, they message me.

I also browse the "Make" and "Zapier" expert directories. People there are already looking for automation help and are used to paying for it.

## A Typical Build

Let me walk through a recent lead-enrichment build.

**Step 1:** I record a Loom video of the client doing the work manually. I watch for copy-paste steps, waiting periods, and decision points.

**Step 2:** I map the workflow on paper. Trigger: new row in Google Sheets. Action 1: domain lookup. Action 2: email finder. Action 3: update Airtable. Action 4: Slack notification if confidence is below 80 percent.

**Step 3:** I build it in Make using sample data, not live client data. I run it ten times to check edge cases.

**Step 4:** I hand over a two-minute screen recording showing how to turn it on and off. I do not give clients editor access to my Make account. I export the blueprint and let them import it into their own workspace.

**Step 5:** I invoice 50 percent upfront and 50 percent on delivery.

## Pricing

I price by the problem, not by the hour.

- Simple one-app Zapier automation: $250 to $400
- Multi-step Make workflow with two apps: $500 to $900
- Custom Python scraper with
