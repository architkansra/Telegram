# Automation side hustles

# The Automation Side Hustle That Paid for My Daughter's Braces

Three years ago I was a mid-level ops manager at a logistics company, billing about 50 hours a week and carrying a car loan I regretted. I started building small automations for clients on the side. Not AI hype automations. Boring ones: moving CSVs between tools, routing form submissions, generating weekly reports. Last year that side income cleared $4,200 in a single month, and it covered my daughter's orthodontist payments without touching my salary.

This is the playbook I wish someone had handed me on day one.

## What I actually sell

I don't sell "automation." Clients don't wake up wanting that. They wake up wanting the thing the automation produces. So I sell outcomes:

- "Your new leads go into the CRM, get a welcome email, and create a Slack alert within 60 seconds."
- "Every Monday at 7am, your team gets a one-page PDF of last week's sales by rep."
- "When a customer cancels, a churn-retention sequence fires and a task lands on your account manager's board."

I package these as fixed-scope builds, not hourly work. A typical build runs $400 to $900, takes me 4 to 12 hours, and I charge a $75 to $150 monthly retainer for monitoring and small tweaks. Retainers are where the money stabilizes. Builds are lumpy.

## The stack I use and why

I kept the tool list short because every new tool is a support burden later.

- **Make (formerly Integromat)** for complex logic with branching and error handling. Roughly 70% of my work.
- **Zapier** when the client already has it or the integration is trivial. I charge the same; I just build faster.
- **n8n** (self-hosted on a $5 VPS) for clients with data-residency needs or high volume where per-task pricing would eat them alive.
- **Google Sheets + Apps Script** for clients who can't afford or won't adopt anything new. Surprisingly common. Surprisingly profitable.
- **Browser automation with Playwright** for the nasty cases where a vendor has no API. I wrap these in a small Node service and run them on a schedule.

I deliberately avoided RPA tools like UiPath. They're powerful, but the licensing and certification overhead would have turned me into a consultant for someone else's product.

## Finding clients without a portfolio

I had zero case studies when I started. So I did the unglamorous thing: I made a list of 40 local businesses I already patronized (my dentist, the gym, two restaurants, a realtor, an accountant) and offered each one a single free automation worth about $300, with the condition that they'd let me document it as a case study and refer me if it worked.

Six said yes. Four of those became paying retainer clients within 90 days. One became my biggest single client at $1,400/month.

The pitch was never "I build automations." It was: "I noticed your front desk re-types the same intake form into three systems. I can make that take zero seconds. May I try it for free?"

## The build process I standardized

Every project follows the same five steps. Deviating from this is where I used to lose money.

1. **Discovery call, 20 minutes.** I ask them to screen-share their actual process, not describe it. People describe aspirational versions of their workflows. The screen share reveals the truth: which fields are actually filled, which steps get skipped, where the copy-paste happens.
2. **Written scope doc, 1 page.** What triggers, what actions, what error handling, what's explicitly out of scope. Client signs off in email before I build. This single document eliminated 90% of my scope creep.
3. **Build in a staging workspace.** Never in their production account until it's tested.
4. **Test with their real data, not mine.** Fake data passes too easily. I ask for a sample export, mask the PII if needed, and run 50+ real-ish records through.
5. **Handoff doc + 30-minute training call.** A Loom video they can rewatch plus a one-page cheat sheet. Clients who understand their automation don't break it.

## Pricing lessons learned the hard way

- **Don't charge hourly.** Clients will micromanage the clock and you'll resent the simple builds that took you 20 minutes because of your experience.
- **Don't do "unlimited revisions."** Scope the revision rounds explicitly. I allow two rounds of tweaks post-launch; everything else is a new quote.
- **Bill the retainer upfront, annually if they'll do it.** One client paid me $1,800 for the year instead of $150/month. That single payment funded a family vacation.
- **Raise prices every six months.** I started at $200/build. I'm now at $650 minimum. Nobody who valued the work flinched. The ones who flinched weren't clients I wanted anyway.

## The honest limitation

The failure mode of this business is maintenance. Automations break when vendors change their APIs, when clients edit a Google Sheet column header, when a password expires. If you're not careful, you end up running a help desk instead of a business. My solution was to cap retainer clients at 12 and to build heavy error notifications into every workflow so I hear about failures before the client does. Even so, I spend roughly 6 to 8 hours a month on break-fix across all clients. That's the tax on the recurring revenue, and I'd rather it were zero, but I haven't found a way to eliminate it without hiring, which changes the economics entirely.

## Where to start this weekend

Pick one workflow you do manually that you could automate for yourself. Build it. Use it for two weeks. Then find one person you know who has a similar problem and offer to build theirs free in exchange for a testimonial and a referral. That's the entire flywheel. No course, no certification, no fancy website. Just one working automation and one happy human at a time.
