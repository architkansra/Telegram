# Automation side hustles

# How I Run an Automation Side Hustle

I automate repetitive data movement for small businesses. My clients are usually solo operators or small teams who copy information between the same three tools every morning. I replace that manual work with a scenario that runs in the background.

Here is how the business works, what I charge, and where it falls short.

## The offer

I sell two things: a setup fee and a monthly maintenance retainer.

The setup fee covers discovery, building, testing, and documentation. It ranges from $500 to $1,500 depending on how many apps are involved and whether I need custom code. The retainer covers monitoring, fixes when an API changes, and minor adjustments. It ranges from $150 to $400 per month per automation.

Right now I manage six active automations. That produces roughly $1,800 in recurring monthly revenue, plus occasional setup projects. I work on this about ten hours a week outside my full-time job.

## A real example

One client runs a property management business. Every week they exported new tenant leads from a form tool into a CSV file, opened the file in Google Sheets, cleaned the phone numbers, and manually entered the rows into their CRM.

I replaced that with a four-step scenario:

1. A webhook catches the new form submission.
2. A formatter normalizes the phone number and splits the full name into first and last fields.
3. A router checks whether the email already exists in the CRM to prevent duplicates.
4. If it is new, the module creates the contact and sends a Slack message to the leasing agent.

Tools used: Make, Google Sheets, Airtable, Gmail, Slack.

The setup fee was $900. The retainer is $250 per month. The client saves about five hours of manual work every week.

## My stack

I keep the toolset small so I do not spend my weekends learning new platforms.

- **Orchestration:** Make or Zapier, depending on which one has cheaper operations for the volume.
- **Data storage:** Google Sheets for simple logs, Airtable when the client needs a visual interface, PostgreSQL if I am writing custom Python.
- **Custom code:** Python scripts run on AWS Lambda or GitHub Actions when I need to scrape a site or transform data in a way no no-code module supports.
- **Authentication:** OAuth2 where available, API keys stored as environment variables, never hardcoded.

## How I find clients

I do not run ads. I look for businesses that post about manual data entry in niche Facebook groups, Reddit threads, and local Slack communities. I search for phrases like "copy and paste," "export CSV," and "manually enter."

When I find one, I send a short message describing the exact task I saw them complaining about and offer to record a free Loom video showing how I would automate it. That video usually does the selling for me.

## Pricing math

| Item | Price |
|------|-------|
| Simple setup (2 apps, 1 trigger) | $500–$800 |
| Complex setup (3+ apps, conditional logic) | $1,000–$1,800 |
| Monthly retainer | $150–$400 |
| Emergency fix outside retainer | $150/hour |

I invoice the setup fee upfront and the retainer on the first of each month. I use Stripe for payments and a simple contract that says I am not liable for data loss caused by third-party API outages.

## The honest limitation

This is not passive income. Automations break when a vendor changes an API endpoint, renames a field, or updates its authentication flow. I receive failure alerts and have to patch the scenario, sometimes
