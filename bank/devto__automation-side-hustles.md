# Automation side hustles

# How I Built a Side Hustle Selling Small Automations

I started selling small automations after I built one for my own invoicing and realized other freelancers had the same problem. The version I sell now takes a form submission, checks if the client exists in a spreadsheet, generates a PDF invoice, emails it, and logs the payment status. I charge a flat fee to build it and a smaller monthly fee to keep it running.

Here is how the work actually looks.

## The stack I use

I keep the toolbox small. Most clients do not need enterprise software.

- **Make** (or Zapier) for the workflow logic
- **Google Sheets** as the database
- **Gmail** and **Slack** for notifications
- **DocuSign** or **HelloSign** for signatures
- **Python** with **Selenium** only when a website has no API and I need to scrape or fill forms

I avoid custom hosting. Everything runs in the cloud so I do not have to manage servers.

## What I actually sell

The most common request is lead intake. A service business gets inquiries through a website form. They want the lead added to a spreadsheet, a welcome email sent, and a task created in their project board. I build that once and hand it off.

Pricing:

- Simple 3-step workflow: $150 to $250
- Multi-step workflow with conditional logic: $300 to $500
- Workflow that calls a private API or scrapes a site: $600 and up
- Ongoing maintenance: $50 to $100 per month

I usually cap my active client load at two so I have time to fix broken connections without missing deadlines.

## A typical build, step by step

1. **Record the manual process.** I ask the client to show me exactly what they do when a new lead arrives. I write down every click, every copy-paste, and every decision point.
2. **Map it in a spreadsheet.** I list the trigger, the actions, and the data that moves between them. If the client cannot explain it in a sheet, I do not build it yet.
3. **Build in Make.** I connect the trigger module to the action modules, add filters for edge cases, and set up error handling so one failed email does not stop the whole scenario.
4. **Test with dummy data.** I run ten fake submissions through the workflow before the client sees it. I check for missing fields, duplicate records, and wrong email addresses.
5. **Record a handoff video.** I walk the client through the scenario, show them where to find logs, and explain what to do if an automation turns red.

## One honest limitation

Automations break when APIs change or when a client adds a column to their source sheet without telling me. I spend roughly one day every two weeks fixing broken connections instead of building new ones. That maintenance time is baked into my monthly fee, but it means I cannot treat the work as purely passive income.

If you want to start, pick one repetitive task you already do, document it in a spreadsheet, and build the smallest version that works. Everything else comes after that first scenario runs without errors.
