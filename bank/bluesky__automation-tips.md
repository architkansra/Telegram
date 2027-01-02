# Automation tips

# Automation tips I actually use

I run 4 small side projects. Here's what I automate versus what I deliberately don't.

**Automate the boring stuff:**
- Invoice reminders via Stripe + Zapier. 12 minutes to set up, saves roughly 4 hours a month of chasing.
- A weekly analytics digest piped to a Slack channel so I never open 3 dashboards manually.
- A tiny shell script that renames downloaded files as `YYYYMMDD-source-originalname` so I stop losing screenshots.

**Don't automate judgment:**
I tried auto-replying to support emails with a classification model. Bad idea. It misread tone, over-promised on one ticket, and I lost a client I'd had for 18 months. The $20/month I saved wasn't worth it.

**The order that worked for me:**
1. Zapier or n8n for glue between apps
2. Shell scripts for local repetitive tasks
3. Cron only after the first two break twice

**The honest trade-off:** automating the predictable 80% takes one afternoon. Automating the judgment-heavy 20% costs trust you can't buy back. I automate until a human decision is needed, then I stop the chain with a review step. Every automation I build ends in a "confirm?" gate somewhere.
