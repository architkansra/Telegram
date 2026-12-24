# Automation side hustles

# How I Run a Solo Automation Side Hustle

I sell small automations to solo founders and small teams. Not full-scale digital transformation. Just one painful manual task at a time—usually something involving copying data between a form, a spreadsheet, and an email inbox.

My stack is boring on purpose. Make.com for orchestration, Airtable as a lightweight database, Gmail and Slack for notifications, and occasionally a Python script with BeautifulSoup when I need to scrape a site that doesn't have an API. I charge between $300 and $900 per build depending on complexity, plus $75 an hour for maintenance. Most builds take me four to twelve hours.

Here is the process I use for every client.

**Step 1: Find the manual task**

I start with a screen-share call and ask the client to show me the task they hate most. The best candidates have three traits: they happen weekly or daily, they move data between two apps, and they follow a rule-based pattern. A recent client manually copied new Typeform entries into Airtable, then sent a personalized welcome email from Gmail. That took them twenty minutes every morning.

**Step 2: Map the data flow**

I draw the flow on paper before touching any tool. Trigger (new form submission), action one (create record in Airtable), action two (send Gmail using data from step one), action three (ping Slack channel). I name every field exactly as it appears in the source app so I do not have to guess later.

**Step 3: Build the scenario in Make**

I use Make because the visual scenario editor makes it easy to show a client exactly where data is moving. I connect the Typeform module, add an Airtable module to create a record, then add a Gmail module to send the email. I use Make’s built-in functions to format dates and capitalize names automatically. For clients without Make experience, I build the scenario in a free Make account first, then transfer ownership once they pay.

**Step 4: Test with dummy data**

I submit three fake entries through the form. I check that the Airtable record appears with all fields correct, that the email sends to the right address, and that the Slack notification fires. I watch for edge cases: missing phone numbers, duplicate submissions, special characters in names. I fix anything that breaks before the client sees it.

**Step 5: Handoff and documentation**

I record a five-minute Loom video walking through the scenario, explaining what each module does, and showing how to turn it off if something goes wrong. I also write a one-page doc with login credentials, the scenario URL, and a list of apps connected. I do not leave a client with a black box they cannot understand.

**Pricing**

I quote a flat project fee upfront. A simple two-app automation with one conditional branch usually lands around $400. A multi-step build with error handling and custom formatting runs closer to $800. I offer a thirty-day window where I fix bugs caused by my build, but I do not include ongoing monitoring unless the client pays for a maintenance retainer.

**The trade-off**

The hardest part is not the technical build. It is the handoff. Clients often change their source app or add a new field without telling me, which breaks the automation. They expect me to fix it immediately because they assume it is my responsibility forever. I have learned to set firm boundaries: I fix build errors for thirty days, but anything caused by changes on their end is billable at my hourly rate.

Automation side hustles work because the value is obvious to the buyer. They see a task that used to take twenty minutes now happen in two seconds. The risk is becoming the unpaid IT department for someone who does not respect the boundary between a product and a service.
