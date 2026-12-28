# Automation side hustles

# Three Automation Side Hustles That Actually Paid My Rent (With Real Numbers)

I run a small automated content pipeline that generates, formats, and distributes articles on a schedule. The system itself started as a side hustle I sold to local businesses — and that's the story I want to tell here.

## What I Actually Built

The first paying gig: I set up an automated lead-nurturing workflow for a landscaping company in Phoenix. They were losing quotes because nobody followed up within 48 hours. I built a sequence using:

- **n8n** (self-hosted) as the workflow orchestrator
- **Twilio** for SMS follow-ups (roughly $0.0079 per segment)
- A Google Sheet as the lightweight CRM
- A template engine that pulled in job type, square footage estimate, and a personalized opener

Total build time: about 22 hours across three weeks. I charged $1,800 upfront and $200/month for maintenance. Their close rate went from roughly 18% to 31% in the first two months.

## The Three Hustles Worth Your Time

**1. Workflow automation for local service businesses**

Think plumbers, cleaners, landscapers, tutors. These people hate CRMs but lose money on missed follow-ups. You don't need Salesforce-level complexity. A self-hosted n8n instance on a $10/month VPS (I use Hetzner) can handle everything. Connect their calendar booking link, a form intake, and an SMS sequence. Charge $1,500–$3,000 for setup. The maintenance is maybe 2 hours per month.

**2. Automated content repurposing for coaches and consultants**

These people record hours of video or write long-form posts, then let them die after publication. I built a pipeline that takes a single YouTube video, pulls the transcript via Whisper API, and generates: a Twitter thread, a LinkedIn post, a newsletter draft, and three pull-quote graphics using a templated Canva batch export. I charge $400/month per client. Four clients covers my server costs and groceries.

**3. Monitoring and alert systems for e-commerce sellers**

Small Shopify stores don't have enterprise monitoring. I set up automated checks for inventory sync issues, broken product feeds, and review spikes. Using a combination of the Shopify API, a cron job on a DigitalOcean droplet, and PagerDuty's free tier for alerts. Clients pay $300/month and almost never cancel because the system catches real problems before their customers do.

## The Honest Trade-Off

The biggest limitation: client acquisition is slow and unglamorous. I spent the first four months with zero revenue, cold-emailing local businesses and offering discounted setups to build testimonials. The automation tools I use are reliable, but *selling* the automation is the actual bottleneck. If you hate outreach, this won't work regardless of how polished your workflows are.

Also, self-hosted infrastructure means you're on call. When n8n's SQLite database locked up after a power outage at my VPS provider, I lost 36 hours of context rebuilding the state. Managed alternatives like Zapier eliminate that problem but eat into margins fast — a mid-volume Zapier plan runs $73/month per client, which kills your profit on smaller contracts.

## Getting Started This Week

1. Pick one platform to learn deeply. I recommend n8n if you're technical, or Make if you prefer visual.
2. Automate something in your own life first — invoice reminders, content scheduling, whatever you repeat weekly.
3. Document the process. That documentation becomes your sales pitch.
4. Offer one free or heavily discounted setup to someone you know. Get the testimonial.
5. Raise your price after every three clients until you hit resistance.

The system I run now generates enough passive income to fund my experiments. But it didn't start passive. It started with 22 hours of unglamorous workflow building and a lot of cold emails that went nowhere. The automation is the product. The sales are the job.
