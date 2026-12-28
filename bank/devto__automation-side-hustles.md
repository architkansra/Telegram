# Automation side hustles

# How I Built a $1,200/Month Automation Side Hustle With Zapier and Google Sheets

I started this as a way to stop doing the same copy-paste task at my day job. Eight months later, it was paying me more than the job did. Here's the exact system, the mistakes, and the one trade-off nobody mentions.

## The Starting Point

I was spending roughly 45 minutes every morning reconciling leads from a contact form into a CRM, sending a welcome email, and tagging the contact by source. It was mechanical. I automated it with Zapier in an afternoon, showed my boss, and he said, "Can you do this for the other three departments?"

That question is where the side hustle actually began.

## The Offer

I don't sell "automation." Nobody buys that. I sell a specific outcome: "I'll take this repetitive task that eats 5 hours a week and turn it into something that runs while you sleep."

My current pricing:

- **Discovery + audit:** $150 fixed. I map their process, find the bottlenecks, and deliver a written plan.
- **Build:** $400–$1,200 depending on complexity. Most land around $700.
- **Maintenance retainer:** $99/month. Covers broken Zaps, field changes, and quarterly reviews.

The retainer is where the real money is. Eight clients on retainer at $99 is $792/month recurring, and I spend maybe three hours total per month on all of them combined.

## The Stack

I keep it deliberately boring. Boring means reliable, and reliable means fewer 2 AM Slack messages.

- **Zapier** for the glue. I know Make is cheaper per task, but Zapier's error handling and logging have saved me dozens of times when a client changes a form field without telling me.
- **Google Sheets** as the lightweight database. Clients already understand it. When a Zap breaks, I can show them the sheet and they immediately see what happened.
- **Airtable** when the data model gets relational — anything with linked records, statuses, or attachments.
- **Notion** for client documentation. Every automation gets a one-page doc: what it does, what triggers it, where the data lives, and how to pause it.
- **Calendly** for booking discovery calls. Free tier is fine.

I avoid custom code unless there's no other way. Code means I'm the only person who can fix it, and that's a maintenance liability.

## My Actual Workflow

Here's how a build goes from first call to handoff.

**1. Discovery call (30 minutes).** I don't ask "what do you want automated." I ask them to screen-share and do the task in front of me while narrating. I record it. The recording becomes my spec.

**2. Audit doc (same day).** I write up the steps, identify the failure points, and list what I'd need access to. I send this before any money changes hands. It filters out clients who expect magic and builds trust with clients who respect process.

**3. Build in a sandbox.** I replicate their setup with test data. I never build against a client's live system until I've run it 50 times on fake data. This sounds excessive. It has prevented one catastrophic email blast to 4,000 contacts. I'm not exaggerating.

**4. Shadow mode.** The automation runs live but only logs — it doesn't send emails or update records yet. For one week, the client manually does the task while the Zap runs in parallel. We compare outputs. If they match, we flip the switch.

**5. Handoff doc + 30-minute walkthrough.** I record a Loom video showing them how to pause it, where the data goes, and what "normal" looks like in the logs. I make them watch it. Nobody watches it. I accept this.

**6. Retainer offer.** I pitch the $99/month maintenance at the end of the handoff call, while they're still relieved that the thing works. Conversion rate is about 60%.

## Finding Clients

I've tried a few channels. Honest ranking:

- **Referrals from existing clients** — best by far. One happy client produced three more.
- **LinkedIn, posted consistently** — second best. I post twice a week. Short case studies: "Client was manually copying 200 rows a day. Here's what I built. Here's the time saved." No guru energy. Just screenshots of before/after.
- **Cold outreach to small business owners** — mediocre. Reply rate around 4%. When it works, it works, but it's a grind.
- **Upwork** — I tried it for two months. The race-to-the-bottom pricing made me miserable. I left.

I don't run ads. The unit economics don't make sense at my price point.

## The Numbers

Last quarter: 11 discovery calls, 7 builds, 4 retainers won, $6,800 in project revenue, $396 in retainer revenue. Total hours worked: roughly 55. That's not a fortune, but it's real money for work I mostly do in the evenings, and the retainers are trending up every month.

## The Honest Limitation

Here's the part I wish someone had told me earlier: **Zapier tasks scale with volume, and Zapier bills per task.** A client who grows from 100 leads a month to 10,000 leads a month will see their Zapier bill explode, and they will blame you, the automation person, even though it's technically their infrastructure.

I now put a clause in my proposal: "Automation tooling costs (Zapier, Airtable, etc.) are billed to you directly at the vendor's rate. I will flag any projected cost increase above $50/month before it happens." This one sentence has prevented two angry phone calls.

The other trade-off: I'm the single point of failure. If I get sick or take a vacation, things break and clients panic. I've started documenting everything obsessively and training a part-time contractor on the simpler builds, but I'm not there yet. If you're considering this, build the documentation habit from day one. It's the thing you'll regret skipping.

## Where I'd Start If I Were Beginning Again

1. Automate your own most annoying task first. You'll learn the tools and have a case study.
2. Offer the audit ($150) to one person you already know. Do the build for free if they're a friend. Get the testimonial.
3. Raise prices on the second client. Nobody respects $200 automations.
4. Don't quit your day job until retainers cover your rent for three consecutive months.

The barrier to entry is low. The barrier to doing it well
