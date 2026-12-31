# AI tools for passive income

# How I Built a $400/Month Passive Income Stack With AI Tools (And Where It Breaks)

I didn't set out to build a passive income stream. I set out to stop doing the same repetitive tasks manually.

Six months in, the stack generates roughly $400/month across three channels. It's not life-changing money. It covers my AWS bill, a few subscriptions, and the occasional hardware upgrade. Here's exactly what I built, what it costs, and where the wheels come off.

## The Stack

### 1. Niche Content Site (Affiliate + Ad Revenue)

**Tools:** Claude 3.5 Sonnet for drafting, Surfer SEO for optimization, WordPress on a $6/month DigitalOcean droplet.

**Process:** I maintain a spreadsheet of 200+ long-tail keywords in the "home lab / self-hosting" niche. Each week I pick 3-4, feed them to Claude with a detailed prompt template, then edit the output. The prompt includes my tone guidelines, required sections, and a "don't hallucinate specs" instruction.

**Numbers:** 
- 47 published articles
- ~2,800 monthly sessions (Google Search Console)
- $180-220/month from Mediavine + Amazon Associates
- Time investment: ~6 hours/week

**The prompt template I actually use:**
```
Write a 2,500-word guide for "[keyword]". Target audience: developers/sysadmins running home labs. 
Structure: Problem → Prerequisites → Step-by-step → Common errors → Maintenance.
Tone: Practical, no fluff. Include real commands/configs. Flag any step requiring sudo.
Don't invent version numbers. If unsure, say "check current version."
```

### 2. Micro-SaaS: Log Parser for Homelabbers

**Tools:** GPT-4o for initial scaffolding, Cursor for ongoing dev, Railway for hosting ($5/month), Stripe for billing.

**What it does:** Parses nginx/Traefik/Caddy access logs, detects anomalies (scanners, brute force, misconfigured bots), sends a daily Discord webhook summary. $3/month or $30/year.

**Numbers:**
- 34 paying users
- $102/month recurring
- Churn: ~8% monthly (mostly forgotten subscriptions)
- Time investment: ~2 hours/month maintenance

**The hard part wasn't code.** It was the parser edge cases. Regex for combined log format? Easy. Regex for the 14 custom log formats people actually use? That took three weekends. I still get bug reports about a format I've never seen.

### 3. Digital Product: "Docker Compose Patterns" Guide

**Tools:** Claude for structure/drafting, Gumroad for delivery ($15), Notion for writing/versioning.

**Numbers:**
- 287 lifetime sales
- ~$15-40/month (highly variable)
- One-time effort: ~40 hours over two weeks
- Zero ongoing maintenance

This was the highest hourly rate work. Also the most unpredictable. Some months zero sales. Others spike when someone shares it on Reddit.

## The Real Costs

| Item | Monthly Cost |
|------|-------------|
| DigitalOcean droplet | $6 |
| Railway hobby plan | $5 |
| Surfer SEO (shared seat) | $29 |
| Gumroad fees | ~$2 |
| Domain renewals (3) | ~$1.50 |
| **Total** | **~$43.50** |

Net: ~$350-380/month. Not passive. *Low-maintenance* is the honest term.

## Where It Breaks

**Content site:** Google updates. The March core update dropped my traffic 34% overnight. Recovered in six weeks, but I had zero control. Diversification (email list, direct traffic) is the only hedge.

**Micro-SaaS:** Support doesn't scale. 34 users is manageable. 340 would require hiring or shutting down features. I've deliberately *not* marketed it hard because I don't want to solve that problem yet.

**Digital product:** One-time revenue means zero compounding. Every month starts at zero. I'm working on a v2 with a subscription component (quarterly updates + community) but haven't shipped it.

## The Honest Limitation

**AI didn't build this. I built this using AI.**

The difference matters. Claude wrote the first draft of every article. It scaffolded the SaaS. It outlined the guide. But I:
- Chose the keywords after analyzing competitor gaps
- Debugged the parser when it choked on Cloudflare's log format
- Decided which Docker patterns were actually useful vs. theoretical
- Handled every support email, refund request, and server alert

AI compressed the *execution* time by maybe 60-70%. It didn't replace the *judgment* time. The strategic decisions—what to build, what to ignore, when to pivot—still sit with me.

## What I'd Do Differently

1. **Start the email list on day one.** The content site has no direct relationship with readers. That's an asset I don't own.

2. **Build the SaaS with a plugin architecture from the start.** Hardcoding parsers was technical debt I knew I was taking. Still took it. Regret it monthly.

3. **Price the digital product higher.** $15 signals "cheat sheet." $47 signals "reference implementation." Same content, different positioning.

## The Template If You Want To Copy This

**Week 1-2:** Pick a niche you already work in. List 50 problems you've solved. Pick 3 that have search volume and commercial intent.

**Week 3-4:** Build the smallest version of one solution. Charge for it immediately. Even $1. Validation = money, not compliments.

**Month 2-3:** Document the process. Turn it into content. Use the content to drive traffic to the product. Reinforce the loop.

**Month 4+:** Automate the repetitive parts. Hire for the parts that don't compound. Keep the parts that do.

---

The stack isn't magic. It's a handful of boring tools, a spreadsheet, and consistent weekends. The AI just lets me type faster. The thinking still costs the same.
