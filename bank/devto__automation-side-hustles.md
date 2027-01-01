# Automation side hustles

# How I Run an Automation Side Hustle for Local Service Businesses

The first automation I sold was a two-step workflow: when a customer submits a contact form on a landscaping website, their name and address get added to a Google Sheet and a message pings the owner in Slack. I charged $350. It took me ninety minutes to build.

I do not build custom software. I sell small, repeatable automations to owners who are still copying and pasting data between their website, their spreadsheet, and their inbox. The work is boring, the clients are local, and the income is consistent enough that I treat it as a second paycheck.

Here is how I operate it.

## The offer

I productize one service: lead intake automation. A potential customer fills out a form on the client's website. Instead of the client checking email and manually typing details into a scheduling tool or CRM, the data routes itself. I use three tools almost exclusively:

*   **Make.com** for the workflow logic
*   **Airtable** or **Google Sheets** as the database
*   **Gmail** or **Slack** for notifications

If a client already uses Zapier, I will build in Zapier instead, but I prefer Make.com because the visual scenario editor makes it easier to show a client exactly where their data is going.

## A real build, step by step

Here is the exact process I follow for a standard lead-capture project.

**Step 1: Find the manual task.**  
I ask the client to show me what happens after someone submits their website form. Usually they open Gmail, copy the name and phone number, open a spreadsheet, paste them in, then send a follow-up email. That entire chain is my target.

**Step 2: Map the trigger and the action.**  
Trigger: new response in Typeform or WPForms.  
Action 1: create a row in Airtable with the form fields.  
Action 2: send an email through Gmail to the client with the lead details.  
Action 3: post a message to a Slack channel so the team sees it immediately.

**Step 3: Build the scenario.**  
In Make.com, I connect the Typeform module to an Airtable module using the API key. I map each form field to the corresponding Airtable column. Then I add a Gmail module and write a template that pulls in the lead's name dynamically. I test it with a dummy submission.

**Step 4: Document and hand off.**  
I record a five-minute Loom video showing the automation running end-to-end. I give the client read-only access to the Airtable base and the Make.com scenario. I do not give them admin access to my Make.com account; they get a viewer link so they can see the runs history without breaking the connection.

## Pricing and volume

I charge a flat build fee between $250 and $600, depending on how many apps are involved. A simple Typeform-to-Sheets workflow is $250. If it includes Airtable, conditional logic, and Slack notifications, it moves toward $600.

I also offer an optional maintenance plan for $50 per month. That covers fixing broken connections when an API changes or a password expires. About half my clients take it.

I aim for one to two builds per month. That keeps the side hustle around $500 to $1,200 monthly on top of my full-time job, with most of the work done on Saturday mornings.

## Where I find clients

I do not run ads. I search for local service businesses—cleaners, handymen, HVAC companies, tutors—that have a basic website with a contact form but no obvious automation. I send a short email
