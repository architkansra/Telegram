# Automation side hustles

# I Built Three Automation Side Hustles — Here's What Actually Paid

I didn't start with a grand plan. I was manually copying form submissions into a CRM every morning and got tired of it. That annoyance turned into a small automation I sold to the same company. Then two more followed. None of them required a massive audience or a fancy brand. They required noticing friction that someone else was paying to ignore.

Here are the three that actually made money, what I charged, and what broke along the way.

## Hustle 1: Lead routing for a small real estate agency

A solo agent was losing leads because inquiries sat in an inbox for hours. I built a Zapier flow: new form submission -> Google Sheet row -> instant email to the agent with a click-to-call link -> Slack ping to their assistant. Setup took four hours. I charged $250 for the build and $75 per month for monitoring and small tweaks. The agent happily paid because one closed deal covered a year of my fee.

## Hustle 2: Invoice chasing for a freelance designer

She was spending an evening every week emailing clients about overdue invoices. I wrote a Python script that hit the Stripe API nightly, found invoices past due by 7 and 14 days, and sent templated follow-ups from her Gmail with a payment link. Setup fee $400, no retainer. She sent me a referral within a month, which turned into a second client at the same price.

## Hustle 3: Content repurposing for a solo consultant

He wrote one long newsletter and wanted it sliced into posts for LinkedIn and X. I built a Make scenario: new Airtable record -> OpenAI summary -> two platform-specific drafts -> scheduled via their APIs. $200 per month. The hard part was not the automation. It was tuning the prompts so the drafts sounded like him rather than a generic robot.

## The toolchain I actually use

- **Zapier** for clients who want something they can see and edit themselves.
- **Make** when the logic has branches or needs HTTP modules.
- **n8n** when a client is technical and wants self-hosting or lower running costs.
- **Python + cron** when the job is pure data and I want full control.
- **Airtable or Google Sheets** as the human-facing database.
- **Stripe** for billing so I am not chasing invoices myself.

## How I price

I charge for the build, then a small monthly for monitoring. The build price is a multiple of my estimated hours, never hourly. Clients prefer a fixed number they can approve. The monthly fee exists because automations rot: APIs rename fields, passwords expire, a form changes. If I am not paid to maintain it, it dies and the client blames me.

## Honest limitation

The biggest trap is scope creep disguised as "just one more field." The second trap is that a broken automation at 2 a.m. becomes my emergency. I now require clients to accept a 24-hour response window and I build error alerts into every flow from day one. Even with that, some weeks I spend more time fixing than building. The honest truth: automation side hustles are real revenue, but they behave like small retainers with occasional fire drills, not passive income. If you want truly hands-off money, this is not it. If you want a skill that compounds and pays per project, it works well.

## Where to start

Pick one repetitive task you already do for yourself or a friend. Map the inputs and outputs on paper. Build the smallest version that removes the manual step. Show it to the person who feels the pain. Charge for the build. Add monitoring before you hand it over. Then repeat with the next task, using the same patterns. The leverage comes from templates, not from novelty.
