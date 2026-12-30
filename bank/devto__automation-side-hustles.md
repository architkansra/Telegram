# Automation side hustles

# I Built Three Automation Side Hustles — Here's What Actually Paid Off

I started building automation side hustles the way most people do: a Zapier account, a spreadsheet, and a vague idea that I could "automate something." Three years later, I've had one clear winner, one that barely broke even, and one that taught me more than it earned. This is what happened.

## Side Hustle 1: Automated Lead Qualification for Local Service Businesses

**What it does:** A local plumber, electrician, or HVAC company gets leads from their website, Google Ads, and Facebook. My system routes those leads through a qualification funnel and delivers only hot, ready-to-book prospects to the owner's phone.

**The stack:** Make.com (not Zapier — Make handles branching logic better), Twilio for SMS, a Google Sheet as the CRM, and a simple webhook form built in Tally.

**How it works:**
1. Lead submits a form on the client's website
2. Make checks the zip code against a service area list
3. If in-area: sends an SMS to the owner with lead name, service needed, and a one-tap callback link
4. If out-of-area: sends a polite "we don't serve your area" email and logs it
5. After 4 hours with no response from owner, sends a follow-up SMS to the lead saying "we're still trying to reach you"

**What I charge:** $300/month flat per client. Setup fee of $500.

**Results:** Six clients. $1,800/month recurring. Took me about 12 hours total to build the first version, and each new client takes roughly 2 hours to onboard.

**The trade-off:** This works because local service business owners are terrible at responding to leads. The moment a bigger company sells them a CRM with built-in lead routing, my moat shrinks. I'm not worried yet, but I'm not complacent.

## Side Hustle 2: Automated Report Generation for Small Agencies

**What it does:** Marketing agencies spend hours pulling weekly performance reports from Google Ads, Meta, and Google Analytics. My system generates a branded PDF report and emails it to their client every Monday at 7 AM.

**The stack:** Google Sheets + Supermetrics (for data pulling), a Python script that formats the data, WeasyPrint for PDF generation, and Gmail API for delivery.

**What I charge:** $150/month per agency client. Setup fee of $250.

**Results:** Four clients. $600/month. Sounds good on paper. But the reality is that every time Google changes an API field or Meta renames a metric, my script breaks. I've spent more hours debugging than building. Net effective hourly rate on this one is maybe $25/hour.

**The trade-off:** The revenue is recurring and predictable, but the maintenance burden is real. I keep it running because the clients are loyal and the churn rate is zero, but I'd never build another one from scratch.

## Side Hustle 3: Automated Social Media Repurposing Pipeline

**What it does:** A client records a 10-minute video. My system transcribes it, extracts key quotes, generates three short-form scripts, creates caption text for each, and drops everything into a Notion board for review.

**The stack:** OpenAI Whisper for transcription, Claude API for script generation, Zapier to connect the pieces, Notion as the destination.

**What I charge:** $500 per video package (up to 5 videos per month).

**Results:** I landed two clients. Both churned within three months. The AI-generated scripts were "fine" but never matched the client's voice. The editing loop — human review, feedback, revision — ate the margin alive.

**The trade-off:** This is the hustle I learned the most from. The automation part works. The product part doesn't. You can automate production, but you can't automate taste. If your client cares about voice and tone, AI scripts need heavy human editing, and that kills the margin.

## What I'd Tell You to Start With

Start with lead qualification for local businesses. Here's why:

- The problem is urgent and expensive (missed leads = lost revenue)
- The solution is simple (routing + SMS, not complex AI)
- Business owners understand the value immediately ("you mean I get a text when someone fills out my form?")
- Churn is low because the pain doesn't go away

## The Honest Limitation

Automation side hustles are not passive income. Every system I've built requires maintenance, client communication, and occasional emergency fixes. The recurring revenue is real, but so is the ongoing obligation. If you're looking for "set it and forget it," this isn't it. If you're looking for a way to convert technical skills into monthly revenue with low overhead, it's one of the best paths I've found.

## Tools I Use Daily

- **Make.com** — my default automation platform. Better than Zapier for anything with branching logic.
- **Tally** — free, clean forms with webhook support.
- **Twilio** — SMS delivery. Reliable, cheap, well-documented.
- **Claude API** — for text generation tasks where I need quality over speed.
- **Notion** — client-facing dashboards and review boards.

## Getting Your First Client

Don't build the system first. Find one local business owner, offer to set it up free for 30 days, and ask them to pay $300/month if it generates even one extra booked job. In my experience, one extra booked job for a plumber is worth $300-$800. The math sells itself.

---

*If you're building automation for clients and want to trade notes, I'm always happy to talk shop. The problems are more interesting than the solutions.*
