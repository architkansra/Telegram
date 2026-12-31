# Automation side hustles

# How I Run an Automation Side Hustle Without a Computer Science Degree

I charge $450 to move data between two apps that don't talk to each other. The setup takes me about four hours. I do this on weekends while keeping a full-time job.

My first client was a local property management company. They were manually copying lease details from a web form into a spreadsheet, then emailing that spreadsheet to a cleaning crew. I connected the form to Airtable using Make, added a Slack notification, and handed them a Loom video showing how it worked. They paid me $600 upfront and $100 a month for maintenance.

Here is how the side hustle is structured.

## The Offer I Actually Sell

I don't sell "automation consulting." That phrase means nothing to a small business owner. I sell specific outcomes:

- When someone fills out your contact form, their details go straight into your CRM and you get a text message.
- New orders from your website are added to your shipping spreadsheet and flagged if the address is invalid.
- Appointment reminders go out 24 hours before a booking, automatically.

I price flat fees per workflow plus a monthly retainer for monitoring. A simple two-app sync runs $350 to $700. A multi-step workflow with conditional logic runs $1,200 to $2,500. The retainer is usually $75 to $150 per month, which covers checking error logs and fixing broken connections when an API changes.

## My Stack

I use four tools almost exclusively:

- **Make** (formerly Integromat) for visual workflow building. It handles complex logic better than Zapier, and the free tier is enough to build and test before a client pays.
- **Airtable** as a lightweight database when the client needs something more structured than a Google Sheet but less formal than SQL.
- **Google Workspace** (Sheets, Gmail, Forms) because most small businesses already live there.
- **Loom** for handoff videos. I record a five-minute walkthrough instead of writing a thirty-page manual.

I do not write custom Python scripts for client work unless the task is impossible in Make. Maintaining custom code for non-technical clients creates support burden I do not want on weekends.

## Finding Clients Without a Portfolio

I started with cold email to local businesses. My template was one paragraph: I named a specific manual task I saw on their website, explained the fix in one sentence, and attached a two-minute Loom demo built with a fake account. Out of fifty emails, I got three replies and one paying client.

After that, referrals did the work. One property manager referred me to a landscaping company, which referred me to a law firm. I now get most leads through word of mouth, but I still send ten cold emails every month to keep the pipeline full.

## A Typical Build

1. **Discovery call** (30 minutes): I ask the client to show me their most hated repetitive task. I record the screen.
2. **Mapping** (30 minutes): I draw the steps on paper—trigger, action, condition, output.
3. **Build in Make** (2–4 hours): I connect the apps, add filters, and test with dummy data.
4. **Handoff** (1 hour): Loom video plus a shared Google Doc with login credentials and a "what breaks and who to contact" section.
5. **Maintenance**: I check the Make scenario execution log once a week. If a module errors, I fix it or email the client.

## The Honest Trade-off

The biggest limitation is platform dependency. If Make changes its pricing, or if a client's app updates its API and breaks the connection, I am responsible for fixing it during my own time.
