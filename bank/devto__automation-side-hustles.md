# Automation side hustles

# How I Run an Automation Side Hustle Without Writing Code

I started selling simple automations to local service businesses two years ago. My first client was a residential cleaning company that was losing leads because inquiries sat in a Gmail inbox for hours before someone replied. I connected their website contact form to a spreadsheet, an auto-reply email, and a calendar booking link. They paid me $650 to build it and $150 a month to keep it running. I now have six clients on similar retainers, and the work takes me about four to eight hours a month once everything is stable.

Here is exactly how I do it, what I charge, and where it falls short.

## The Stack I Use

I do not write custom code. I use no-code tools that connect through APIs.

- **Make** (formerly Integromat): the glue between apps. I use the free tier for personal testing and the Core plan for client work.
- **Google Forms** or **Tally**: client intake forms. Tally has a more generous free plan and looks better on mobile.
- **Google Sheets**: the database where every lead gets logged.
- **Gmail**: automated replies and internal alerts.
- **Google Calendar**: booking links and reminder events.

The total software cost for a basic setup is under $30 per month, most of which the client pays directly.

## One Concrete Example: Photographer Inquiry Automation

A wedding photographer client was copying and pasting inquiry details from a form into a spreadsheet, then emailing a PDF pricing guide, then manually creating a calendar event. I replaced that with a five-step workflow.

1. A couple submits the inquiry form on the photographer's website.
2. Make watches for new form submissions and triggers instantly.
3. Make adds a row to a Google Sheet with the name, email, wedding date, and venue.
4. Make sends an automated Gmail reply with the pricing guide attached and a Calendly link to book a call.
5. Make creates a Google Calendar event titled "Discovery Call - [Client Name]" and adds the photographer as a guest.

The photographer now gets an email notification the moment a lead arrives, and the lead gets a professional response within seconds instead of hours.

## What I Charge

- **Setup fee:** $400 to $900 per automation, depending on how many apps are involved and whether I need to clean up the client's existing data.
- **Maintenance retainer:** $100 to $200 per month. This covers monitoring, fixing broken connections when an app updates, and minor tweaks like changing an email template.

Most of my clients pay the retainer because they do not want to log into Make and troubleshoot a failed scenario at 9 p.m. on a Saturday.

## How I Find Clients

I do not run ads. I look for businesses that still handle lead capture by hand: photographers, personal trainers, home inspectors, and boutique accounting firms. I send a short email pointing to a specific form on their website and offer to record a two-minute Loom video showing what happens when someone submits it. If I see a manual step, I mention it and offer a free 15-minute audit. Roughly one in four audits turns into a paid project.

## The Honest Limitation

Automation is not passive income. Apps change their APIs, form fields get renamed, and authentication tokens expire. When a connection breaks, the lead stops flowing, and the client texts me. I spend roughly one hour every six weeks fixing something that stopped working because a third-party service updated its platform. If you hate troubleshooting integrations, this side hustle will frustrate you.

If you can tolerate occasional maintenance, the model scales because you build the same workflow once and sell variations of it to different clients in the same industry.
