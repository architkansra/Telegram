# AI tools for passive income

# How I Built a $400/Month Passive Income Stack Using AI Tools (And Where It Breaks)

I didn't set out to build a passive income stream. I set out to stop doing the same repetitive tasks across three side projects.

Twelve months later, the stack runs with about two hours of maintenance per month and deposits $387–$423 into my business account like clockwork. Here's the actual architecture, the tools that earned their keep, and the one thing nobody mentions in the "AI passive income" tutorials.

## The Stack That Actually Works

### Content Generation: Claude + Custom Prompts → Ghost CMS

I tried every AI writing tool. Most produce generic fluff that ranks for two weeks then disappears. What works: a prompt library I built for Claude that encodes my voice, structure preferences, and SEO requirements.

**The prompt template I use for every article:**

```
Write a 1,800-word tutorial on [TOPIC] for developers who [SPECIFIC PAIN POINT].
Voice: Senior engineer explaining to mid-level colleague. Concrete, opinionated, no fluff.
Structure: Problem → Why existing solutions fail → My approach (with code) → Trade-offs → When not to use this.
Include: 3+ code blocks, 1 comparison table, 1 "gotcha" section.
SEO: Target "[LONG-TAIL KEYWORD]" naturally in H2s and first 100 words.
```

**Numbers:** 14 articles published, 11 ranking page 1 for target keywords, 2,400 monthly organic sessions combined. Cost: $20/month Claude Pro.

### Image Generation: Midjourney + Batch Processing → Cloudinary

Custom illustrations for every article used to take 3–4 hours per post. Now: 15 minutes.

I built a Node script that reads my article frontmatter, extracts section headers, generates prompts using a template, hits Midjourney's API (via a third-party wrapper since they don't have an official one), uploads to Cloudinary, and injects optimized URLs back into the markdown.

**The prompt template:**
```
Technical illustration, [SECTION TOPIC], clean line art style, limited palette: #1a1a2e, #16213e, #e94560, #ffffff, isometric view, minimal detail, developer audience, no text, 16:9 aspect ratio --v 6 --ar 16:9
```

**Numbers:** 84 custom images generated, $10/month Midjourney, $5/month Cloudinary, saves ~40 hours/month vs. manual creation.

### Distribution: n8n Workflows → Multiple Platforms

This is where the "passive" part actually happens. I built three n8n workflows:

1. **Publish → Syndicate:** Ghost webhook triggers → formats for Dev.to, Hashnode, Medium (canonical URLs preserved) → publishes via their APIs
2. **Social Slice:** Same webhook → extracts 3–5 tweet-sized insights → schedules via Buffer API over 14 days
3. **Newsletter Digest:** Weekly cron → queries Ghost API for new posts → renders MJML template → sends via SendGrid

**Numbers:** 3 workflows, 0 manual posts since January. Dev.to drives 60% of referral traffic, newsletter 25%, organic search 15%.

### Monetization: Digital Products + Affiliate (Not Ads)

I tested AdSense, Carbon, EthicalAds. At 2,400 sessions/month, ads made $12–$18. Not worth the UX cost.

Instead:
- **$29 course:** "Debugging Production Node.js Memory Leaks" — 47 sales in 8 months ($1,363 total)
- **$9 template pack:** "Production-Ready Express.js Project Structure" — 112 sales ($1,008)
- **Affiliate:** DigitalOcean, Linear, Raycast links in relevant tutorials — ~$85/month

**Numbers:** $387–$423/month average. 92% from products I own, 8% affiliate.

## The Honest Limitation Nobody Talks About

**The stack rots without domain expertise.**

AI didn't choose the topics. I did — based on pain points I've actually debugged at 2 AM. AI didn't validate the course content. I did — by teaching it live to three junior devs first. AI doesn't update the Express template when Express 5 drops. I do — and that's the two hours/month maintenance.

If you feed this stack generic "how to make money online" prompts, you'll get generic content that converts at 0.1%. The AI amplifies expertise. It doesn't replace it.

## What I'd Change If Starting Over

1. **Build the email list first.** The newsletter (1,240 subscribers, 42% open rate) drives 3x the course revenue per visitor compared to organic search. I waited six months to start it.
2. **Skip the custom image pipeline initially.** Midjourney + manual upload would've saved two weekends of n8n debugging. The automation paid off at article #8.
3. **Price the course at $49, not $29.** Conversion rate barely moved when I tested it. Left ~$900 on the table.

## The Replicable Part

You don't need my exact stack. You need:
- One content engine (Claude/GPT + prompt library)
- One distribution engine (n8n/Zapier/Make)
- One product you've validated manually first
- Two hours/month to fix what breaks

The AI tools are commodities. The prompt library, the workflow logic, the product — those are the assets. Build those. Automate the rest.

---

*Running this stack on a $12/month DigitalOcean droplet. Full n8n workflows and prompt templates in [this gist](https://gist.github.com/yourhandle/...) if you want to dissect the plumbing.*
