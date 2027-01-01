# Automation tips

# Automation Tips That Actually Pay Off

I automate exactly three parts of my online earning system: lead capture, payment follow-up, and client onboarding. Everything else stays manual until I have done it by hand at least ten times.

My rule is simple: if a task takes under five minutes and happens less than once a week, I do it manually. If it repeats, I document it first. I record a Loom video of myself completing the task, then build the automation in Make using those exact steps. I run the manual and automated versions side by side for one full billing cycle before I trust the automation with real money.

The stack I use is Tally forms feeding into Make, which creates a row in Airtable and sends a Stripe payment link. That setup has handled hundreds of transactions without me touching it once it was live.

The honest trade-off is maintenance. APIs change, clients upload the wrong file type, and webhooks fail. I spend roughly one morning each month fixing broken connections, and if I am not available to monitor them, revenue can stall until I notice.

Start with one repetitive task. Automate it. Prove it saves time. Then add the next one.
