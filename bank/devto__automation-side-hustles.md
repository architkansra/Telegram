# Automation side hustles

# Five Automation Side Hustles That Actually Pay — and What They Really Earn

I've spent the better part of three years building and selling automated systems for small businesses and individual clients. Not the "passive income on autopilot" fantasy — real automation work that requires maintenance, client communication, and occasional firefighting. But the numbers work out well enough that I'm writing this to save you the six months of scattered experimentation I went through before finding what sticks.

Here's what I run, what each one earns, and where the friction lives.

---

## 1. Automated Invoice Chasing for Freelancers and Agencies

**The pitch:** Small agencies and solo consultants lose thousands to unpaid invoices. They hate sending follow-ups. I build a system that sends a sequence of polite but escalating payment reminders via email and SMS until the invoice is marked paid.

**The stack:**

- Stripe or QuickBooks API for invoice status webhooks
- Make.com (formerly Integromat) or n8n for the sequence logic
- Twilio for SMS, Mailgun for email
- A simple Airtable base as the client-facing dashboard

**Setup time per client:** roughly 4–6 hours the first time, about 30 minutes for each subsequent client once your templates and Make scenarios are cloned.

**Pricing:** I charge $150 setup plus $49/month. I currently have 14 clients on this, which puts me at $686/month recurring plus roughly one new client per month from referrals.

**The honest trade-off:** Every client wants a custom email tone. Some want it to sound like a friendly colleague. Others want corporate firmness. You end up maintaining 14 slightly different copy decks, and when someone's Stripe webhook format changes (it happens), you're debugging at odd hours. I've mitigated this by creating a 15-question onboarding form that forces clients to pick from three pre-written tone templates instead of writing their own.

---

## 2. Review Management Automation for Local Businesses

**The pitch:** Restaurants, salons, dentists, and gyms live and die by Google and Yelp reviews. Most have no system for requesting them. I build an automated post-visit flow: a triggered SMS asking for a review, with a direct link to the correct Google review page based on their specific listing.

**The stack:**

- Zapier or n8n connected to the client's POS or booking system (Square, Calendly, Vagaro, etc.)
- Typeform or a simple web form for a fallback manual trigger
- Google Places API to generate the correct review deep-link
- A monthly report sent via email showing review count, average rating, and response rate

**Setup time per client:** 3–5 hours.

**Pricing:** $200 setup plus $79/month for the automation plus monthly report. I have 9 clients, earning $711/month recurring.

**The honest trade-off:** API access to some POS systems is gated behind higher-tier plans, and you can't always get the client's cooperation to upgrade. I've lost two prospects because they refused to move off a legacy system that doesn't expose a webhook. You need to qualify hard on this during the sales call — ask what system they use before you ever pitch.

---

## 3. Automated Content Repurposing for Podcasters

**The pitch:** Podcasters record 60-minute episodes and then struggle to turn them into social content. I build a pipeline: upload the episode to a shared Drive folder, and within hours they get a newsletter draft, 5 tweet-sized quotes, 3 LinkedIn posts, and a YouTube-short-ready transcript clip — all auto-generated and delivered to Notion or their email.

**The stack:**

- Google Drive folder trigger
- Whisper API (or Deepgram) for transcription
- GPT-4 API for summarization and content generation
- Notion API to push formatted output into a client workspace
- Make.com for orchestration

**Setup time per client:** 6–8 hours for the first build. After that, about 1 hour per new client to configure their brand voice instructions and Notion template.

**Pricing:** $300 setup plus $99/month. I have 6 clients here, earning $594/month recurring.

**The honest trade-off:** API costs eat into margin. GPT-4 calls for a 60-minute transcription and content generation run me about $1.80–$2.50 per episode. If a client publishes daily, that's $60–$75/month in raw API costs before you've done any work. I pass this through as a line item ("usage-based API fee, approximately $X/month") rather than absorbing it. Some clients balk. The ones who don't are the ones publishing weekly or less, which is fine.

---

## 4. Automated Lead Qualification for Real Estate Agents

**The pitch:** Real estate agents get leads from Zillow, Realtor.com, and Facebook ads. Most respond within hours, not days. I build an instant-response system: when a lead fills a form, they get an SMS within 60 seconds with qualifying questions (budget, timeline, pre-approved?), and the agent gets a notification with the answers structured in a dashboard.

**The stack:**

- Tally or Typeform for the intake form
- Twilio for instant SMS
- Airtable as the lead database
- Zapier or n8n for routing logic
- A simple follow-up sequence for unqualified leads (nurture drip)

**Setup time per client:** 5–7 hours.

**Pricing:** $250 setup plus $129/month. I have 4 agents on this, earning $516/month recurring.

**The honest trade-off:** Twilio requires A2P 10DLC registration in the United States, which takes days to approve and sometimes gets rejected without explanation. Each client needs their own brand registration. I've had leads stuck for a week because a client didn't complete the registration steps. I now make A2P registration the first onboarding task — before anything else gets built — and I walk them through it on a screen-share call.

---

## 5. Automated Social Proof Widgets for E-commerce Stores

**The pitch:** Shopify store owners want to show recent purchases ("Someone in Austin just bought this") but don't want to pay $30/month for FOMO-type apps that look generic. I build a custom widget that pulls from their Shopify orders API, filters for recency and geography, and displays a clean notification popup styled to their brand.

**The stack:**

- Shopify Admin API (custom app with read orders scope)
- A lightweight JavaScript widget (I use a shared codebase with per-client CSS overrides)
- Cloudflare Workers for the serverless endpoint that queries orders and serves the JSON
- Client uploads their brand colors and positioning preferences via a simple form

**Setup time per client:** 4–5 hours the first time. Subsequent clients: under 2 hours since the codebase is shared.

**Pricing:** $200 flat fee, no monthly charge. I've done 11 of these, earning $2,200 total with no recurring revenue. This one is purely project-based.

**The honest trade-off:** No recurring revenue means you're constantly prospecting. The work is satisfying and technically interesting, but it doesn't compound. I keep a few of these in my pipeline specifically because they're easy to demo (I show the widget live on my
