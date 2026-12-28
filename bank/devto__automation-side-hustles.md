# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay

I started selling automation services after spending six months manually doing the exact tasks I was selling to automate. That sounds backwards, but it's the reason my offers worked: I already knew where the pain was.

This isn't a "make money while you sleep" post. It's a breakdown of three specific automation side hustles I've run, the tools involved, the realistic income ranges, and where each one breaks down.

## Hustle 1: Zapier/Make workflow builds for small businesses ($500–$2,500 per project)

Small businesses drown in copy-paste work. A real estate agent who manually moves new leads from a web form into a CRM, then sends a welcome text, then creates a calendar invite — that's 15 minutes per lead, times 30 leads a week, times 52 weeks. My first client saved roughly 30 hours a month from a single three-zap workflow.

**What I actually sell:** A fixed-scope "automation audit + build." I charge $500 for a simple two-step integration (form → CRM), and $1,500–$2,500 for multi-step workflows with conditional logic, error handling, and a documented handoff.

**My stack:** Make.com for anything with branching logic or data transformation. Zapier for clients who want to self-maintain afterward, since the UI is less intimidating. I prototype in Make, then sometimes rebuild in Zapier if the client will own it.

**The honest part:** Scope creep is the killer. A client says "while you're in there, can you also..." and suddenly a $500 job is 12 hours. I now write a one-page scope doc with explicit out-of-scope items before taking payment. That single change took my effective hourly rate from about $25 to roughly $60.

## Hustle 2: Data entry and scraping gigs ($200–$800 per month per client)

This is the least glamorous and the most reliable. Local businesses, recruiters, and researchers need clean data pulled from directories, job boards, or competitor sites, deduplicated, and delivered in a specific format.

I use Python with BeautifulSoup and Playwright, outputting to Google Sheets or Airtable. I charge per record: $0.10–$0.30 per clean, verified row. A typical job is 2,000–5,000 rows, so $200–$800.

**The catch that nobody mentions:** Websites change. A scraper that works on Tuesday breaks on Wednesday when the target site updates its markup. I build in a 30% buffer on every quote for maintenance, and I tell clients upfront that the first breakage fix is free, subsequent ones bill at $40/hour. Clients respect that more than pretending it's "set it and forget it."

## Hustle 3: Internal tool builds with no-code platforms ($1,000–$4,000 per project)

This is the highest ceiling. A small agency needs a custom client onboarding portal. A gym needs a member check-in system with automated follow-up emails. These aren't full SaaS products — they're internal tools that would otherwise require a $15k agency build.

I work mostly in Softr + Airtable, or Bubble for anything needing custom logic. Softr's Airtable integration means I can ship a functional portal in a weekend. Pricing is fixed: $1,000 for a simple directory/portal, $4,000 for multi-role apps with automations attached.

**The trade-off:** No-code platforms have ceilings. I've hit a wall twice — once trying to build a scheduling system with complex conflict resolution in Bubble (ended up rebuilding in a small custom React app, which ate the margin), and once when Airtable's API rate limits broke a client's real-time dashboard. I now scope a "platform feasibility check" before quoting, and I decline projects where the platform can't handle the load.

## Finding clients

I've never run ads. My pipeline is three channels:

1. **Upwork and Contra** — competitive, but filtering for "automation" or "workflow" jobs gets less saturated than generic dev work. I apply only to jobs where I can name the exact tool I'd use in the first sentence.
2. **Local businesses via cold email** — I target businesses with 5–20 employees. Larger than that and they have IT; smaller and they can't afford it. A simple email: "I noticed your contact form sends to a general inbox — I can route those automatically to the right person based on subject. Takes 2 hours, costs $300. Want me to show you a 60-second demo?"
3. **Referrals from past clients** — once you deliver one workflow that saves someone hours, they mention you to other business owners. Roughly 60% of my work now comes this way.

## The honest limitation

Automation side hustles have a fundamental tension: the better you are at your job, the less recurring revenue you generate. A perfectly automated system needs you once. I've tried retainer models ($200/month for monitoring and small tweaks), and they work, but only because things genuinely break. You're essentially selling insurance against your own work failing. That's a weird business, and I've made peace with it by pairing one-off builds with the monthly scraping retainers, which are recurring by nature.

## Getting started this month

If you're starting from zero, I'd skip the scraping work initially — it has the lowest margins and the highest maintenance burden. Build one genuinely useful Zapier or Make workflow for a problem you personally have. Document it. Then offer to rebuild it for three local businesses for $250 each, with the explicit condition that you can use the result as a case study. Three case studies and a clear offer description is enough to start charging real rates.

The tooling is cheap. Make has a free tier. Zapier's free tier is limited but usable. Airtable is free for small bases. Your real investment is the 20–30 hours it takes to stop being a beginner at these tools. That's the actual price of entry, and it's the part most people aren't willing to pay.

---

*If you've built automations for clients, I'm curious what your most common "while you're in there" scope creep request is. Mine is always "can you also make it update my spreadsheet."*
