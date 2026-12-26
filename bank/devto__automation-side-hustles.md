# Automation side hustles

# I Built 3 Automation Side Hustles That Actually Earn — Here's the Honest Math

I run three small automation businesses. None of them are "passive income" in the way people sell it on YouTube. Two require me about 4 hours a week each. The third requires me maybe 8 hours a week. Between them they bring in roughly $3,200/month, which is meaningful but not life-changing after costs and taxes.

I want to walk through exactly what each one does, what it costs to run, and what broke along the way — because the gap between "automation side hustle" as a concept and as a lived reality is wider than most content suggests.

## Hustle 1: Automated Invoice Chasing for Freelancers

I built a system that sends polite, sequenced payment reminders to freelancers' clients on their behalf. The freelancer connects their accounting tool (I support FreshBooks, Wave, and QuickBooks), sets a few rules — tone, frequency, escalation — and the system handles the awkward follow-up emails.

**Stack:** Python backend on a $12/month DigitalOcean droplet, PostgreSQL for state, SendGrid for email delivery (free tier up to 100 emails/day, then $15/month), Stripe for billing my clients ($29/month flat).

**How I got customers:** I posted in three freelancer subreddits and a Slack community for freelance designers. Not a sales pitch — I offered the first 20 users free access for 3 months in exchange for feedback. 14 signed up. 9 stayed paid after the trial. 2 churned. Currently at 31 paying users.

**Real numbers:**
- Revenue: 31 × $29 = $899/month
- Costs: ~$30/month (server + email overage)
- Stripe fees: ~$26/month
- Net: ~$843/month
- Time: roughly 3-4 hours/week, mostly bug fixes and support emails

**What broke:** QuickBooks changed their OAuth flow without warning and every QuickBooks-connected user got disconnected for 6 hours. I spent an entire Saturday debugging it. The lesson: if you build on someone else's API, you inherit their breaking changes whether you get notice or not.

## Hustle 2: Automated Content Repurposing for Podcasters

This one takes a podcast episode's audio, generates a transcript, and produces a batch of derivative content: 3-5 Twitter/X posts, a blog post draft, timestamps, and a newsletter blurb. The podcaster reviews and publishes.

I built this because I was doing it manually for a friend's podcast and realized the workflow was 80% mechanical.

**Stack:** OpenAI API for transcription (Whisper) and draft generation, Node.js worker queue using BullMQ, a simple Next.js dashboard for review and editing, Vercel for hosting the frontend, Railway for the backend.

**Pricing:** $49/month per show. That includes up to 8 episodes/month. Overages are $8 per extra episode.

**How I got customers:** I did it the slow way — I found 5 mid-size podcasts (under 2,000 downloads per episode) and cold-emailed them with a free repurposed sample of their most recent episode. Three responded positively. Two became paying customers. One ghosted. From there, referrals did most of the work — podcasters talk to each other.

**Real numbers:**
- Revenue: 11 shows × $49 = $539/month, plus about $80 in overages = ~$619/month
- Costs: OpenAI API runs me about $0.40-0.60 per episode to transcribe and generate. At roughly 50 episodes/month across all clients, that's ~$25-30/month. Hosting ~$10/month.
- Net: ~$575/month
- Time: 3-4 hours/week, but this one is spikier. When someone reports a bad transcript or weird formatting, it eats an hour fast.

**What broke:** The AI-generated blog post drafts were consistently too long and too generic. Podcasters were editing them so heavily that the value proposition felt weak. I added a "custom instructions" field where users can set tone, length, and things to avoid. That cut editing time in half and reduced churn significantly.

## Hustle 3: Automated Social Proof Collection

This is the simplest of the three. A small SaaS company sends me their customer list (or connects their tool), and my system sends a timed email sequence asking for reviews or testimonials at the moment of highest satisfaction — usually right after a successful support interaction or milestone.

**Stack:** Google Apps Script (yes, really) for the core logic, Google Sheets as the database, Gmail API for sending. Total infrastructure cost: $0. I pay $20/month for a Google Workspace account that I already had.

**Pricing:** $19/month for up to 200 review requests/month. $99/month for up to 1,000.

**How I got customers:** Upwork. Someone posted a job looking for exactly this. I quoted $500 to build it custom, delivered the system, then pivoted the conversation to "or you can just subscribe to my hosted version for $19/month." They subscribed. Two other clients came through that first one via the same job board.

**Real numbers:**
- Revenue: 14 clients, mix of $19 and $99 tiers = ~$460/month
- Costs: effectively $0 incremental
- Net: ~$460/month
- Time: 1-2 hours/week, mostly sending new clients through onboarding

**Why Google Apps Script and not something "proper":** Because the clients don't care about my architecture. They care that review requests go out on time and look professional. Apps Script is ugly, slow, and has a terrible debugger. But it's free, it works, and I can make changes in minutes without deploying anything. Over-engineering would have added zero value here.

## The Honest Limitations

**These don't scale without me.** All three businesses hit a ceiling where support requests, edge cases, and new client onboarding eat my time linearly with customers. I'm at roughly 56 paying customers total across all three. Getting to 200 would mean either hiring help or rebuilding everything to be more self-serve, which would take months of unpaid work.

**Churn is constant.** Average monthly churn across my products is about 4-5%. That means I need to add 3-4 new customers per month just to stay flat. I'm not doing aggressive acquisition — mostly referrals and the occasional cold email — so growth is slow and somewhat unpredictable.

**The "automation" is never fully automated.** Invoice chasing works well because the logic is simple. Content repurposing requires human review on every output. Social proof collection occasionally hits a weird edge case (someone replies with a legal threat, someone's email bounces in a way that breaks my sequence logic). Calling these "automated" businesses overstates how hands-off they are.

**Income variance is real.** Some months a client churns and it stings. Some months a bug causes a wave of support tickets. The $3,200 average is that — an average. I've had months at $2,400 and months at $3,900.

## What I'd
