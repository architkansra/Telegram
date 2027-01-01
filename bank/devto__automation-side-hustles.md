# Automation side hustles

# How I Built a $3k/Month Side Hustle Automating Boring Workflows

I didn't invent a product. I just watched people do the same copy-paste work every day and offered to make it stop.

My first paying client was a real-estate broker who manually copied new leads from a Facebook ad form into a Google Sheet, then emailed them a welcome template. It took her about forty minutes a day. I built a two-step automation with Make (formerly Integromat) that did it in under a second. She paid me $400 for the setup and $40 a month to keep it running. That single conversation turned into a side business that now covers my rent.

Here's the exact playbook, including the part that almost killed it.

## Pick a Workflow Someone Already Hates

Don't start with "automation ideas." Start with complaints. I asked five local business owners one question: "What's the last boring task you did that you wish a computer would do?" Every answer was a workflow that already existed in their head but not in their software.

The best candidates share three traits:

- They involve two or more apps that don't talk to each other.
- They're repetitive and high-frequency (daily or more).
- A mistake is annoying but not catastrophic.

Examples that have paid me: lead capture to CRM sync, invoice follow-up emails, appointment reminders from a booking tool to Slack, and daily sales reports emailed to a founder. None of these are clever. That's the point. Clever automations break; boring ones sell.

## The Stack I Actually Use

I keep it deliberately boring so I can maintain everything alone.

- **Make** for multi-step workflows with branching logic. Visual editor, good error handling, runs are cheap.
- **Zapier** when a client already has a Zapier account and wants something simple. I bill the same and let them own the Zap.
- **n8n** self-hosted on a $5 VPS when a client has sensitive data or volume high enough that per-task pricing hurts.
- **Loom** for the handoff video. Non-negotiable.
- **Notion** as a simple client wiki: what each automation does, which accounts it touches, and how to turn it off.

I avoid custom code unless a client specifically needs it. Code you wrote at 2 a.m. is code you debug at 2 a.m.

## Pricing That Doesn't Eat You Alive

I charge a setup fee plus a monthly maintenance retainer. Setup is $300–$800 depending on steps and apps. Retainer is $40–$120 per month per automation. The retainer is the product; the setup is the acquisition cost.

The rule I broke twice and regretted: never quote a flat "I'll automate your business" price. Scope explodes. Always price per workflow, with a written list of triggers, actions, and error behavior. If a client asks for "one more small thing" after delivery, that's a new workflow with a new quote.

## The Delivery Process

1. **Audit call (15 min).** I screen-share and watch them do the task once. I record it. This surfaces edge cases they forgot to mention.
2. **Build in a test environment.** I use sandbox accounts or duplicate sheets. Never build against live data on day one.
3. **Run 20–50 test executions.** I feed it real-ish inputs including a deliberately broken one (empty field, weird character, duplicate row) to see how it fails.
4. **Handoff Loom (5–8 min).** Show the trigger, the result, and exactly how to disable it. Clients who can turn it off sleep better, and they call me less.
5. **30-day warranty.** If it breaks because of something I built, I fix it free. If it breaks because they changed a password or deleted a column, that's a paid fix at an hourly rate.

## The Honest Limitation

The fragility is real. Automations don't fail gracefully when a third-party API changes a field name or a client renames a spreadsheet tab. I've had a perfectly good workflow die at 6 a.m. because an upstream tool shipped an update overnight. That's why the retainer exists and why I check error logs every morning with coffee. If you want passive income, this isn't it. It's recurring revenue attached to recurring maintenance.

The second hard truth: you're on call in spirit even with a retainer. A broken lead-capture flow costs a client money by the hour. I mitigate this with monitoring (Make's error scenarios plus a simple Slack alert) and by only taking clients whose downtime tolerance is measured in hours, not minutes. I don't automate dispatch systems for emergency services, and I don't want to.

## Getting the First Three Clients

Cold outreach worked worst for me. What worked:

- I automated one thing for one business owner I already knew, for free, in exchange for a testimonial and permission to describe the workflow.
- I posted that case study in a local business Facebook group and a niche Slack community. Not "hire me" posts — "here's how I removed 40 minutes of daily manual work, here's the tool stack." Two clients came from that.
- Referrals did the rest. Automation has a visible before-and-after, so
