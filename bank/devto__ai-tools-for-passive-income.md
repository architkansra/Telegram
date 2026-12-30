# AI tools for passive income

# The AI Tools I Actually Use to Build Passive Income (And the One That Didn't Work)

I've been building small digital-income streams on the side for about three years. Most of them failed. The ones that survived share a pattern: they started with a boring, unglamorous job that I automated with AI, and they paid me while I slept because the work had already been done.

This is not a list of "AI will make you rich" tools. It's the stack I settled on after wasting money on twelve different subscriptions, plus the one expensive experiment I'd skip if I started over.

## What "passive" actually means in my experience

Passive income is a misnomer. What it really means is front-loaded work with a long tail. I spend two intense weeks building an asset, then maybe four hours a month maintaining it. The AI tools below are the ones that compress those two weeks into four days.

My current streams, roughly:

- A small portfolio of niche utility websites (Adsense + affiliate)
- Two Notion template packs on Gumroad
- A weekly newsletter with a paid tier
- One dormant SaaS that still trickles in a few hundred dollars a month

All four were built with the same small set of tools.

## The stack

### Claude (Anthropic) — research and first drafts

I use Claude for the unsexy middle of every project: synthesizing twenty tabs of research into an outline, turning messy bullet notes into structured content, and writing the boring glue code that connects things.

Specific example: for one niche site, I needed comparison pages for forty products. I fed Claude the raw spec sheets as CSV, and it produced structured Markdown comparison tables with consistent formatting. That saved me roughly six hours per batch. Over forty products, that's a full workweek.

Cost: $20/month for the Pro tier. It's the one subscription I'd keep if I cancelled everything else.

### Midjourney — product thumbnails and hero images

I sell digital templates. Nobody buys a template with an ugly cover. Midjourney v6 generates the cover art and the mockup backgrounds I use in my listing images.

Specific workflow: I prompt for "clean flat lay of a desk with a laptop showing a Notion dashboard, soft natural light, minimal, muted palette" and get four options. I pick one, upscale, and drop it into a Canva template sized for Gumroad's 1280x720 cover requirement.

Cost: $10/month basic plan. Pays for itself on the first sale of a $12 template.

### Cursor — the boring code glue

I'm not a strong developer, but I can read code and I know what I want. Cursor lets me describe a feature ("add a newsletter signup that posts to my ConvertKit list via their API") and get working code I can paste and test.

The real value isn't speed. It's that I actually finish projects now. Before Cursor, I'd stall on the integration layer for weeks. Now the integration takes an afternoon.

Cost: $20/month.

### Make.com — the actual automation

This is where "passive" becomes real. Make connects my tools so the asset runs without me.

My newsletter workflow: a subscriber fills out a Typeform → Make creates a record in Airtable, adds them to ConvertKit, and sends me a Slack ping. Zero manual steps. I built it once in about ninety minutes.

The mistake I made early: building automations for things I did weekly but not daily. Automation has a maintenance cost. Now I only automate tasks I perform at least three times a week. Anything less, I just do by hand.

Cost: free tier covers most of my volume. I'm on the $9/month Core plan for one high-volume scenario.

### Notion + Gumroad — the storefront

Notion for the product itself, Gumroad for checkout and delivery. Gumroad takes 10% + payment processing. It's expensive compared to Stripe, but it handles tax compliance, EU VAT, and delivery emails. For a side project, that trade is worth it.

## The experiment I'd skip

I paid $297 for a course on "AI faceless YouTube channels." The premise: use AI to generate scripts, voiceovers, and stock footage, then monetize with ads.

I ran it for six weeks. I produced eight videos. Total revenue: $4.12. The channel got no traction because YouTube's algorithm in 2024 heavily favored channels with a consistent human face and voice. The course creator's case studies were from 2022, when the platform behaved differently.

The lesson: AI can compress production, but it can't manufacture audience trust. Platforms reward humans. Use AI to help a human be consistent, not to replace the human entirely.

## The honest limitation

Every one of these tools has a learning curve that nobody talks about. Claude is useless if you can't write a good prompt. Midjourney is frustrating until you understand aspect ratios, stylize values, and the `--v 6` flag. Make.com's interface looks simple and then you hit a 404 on a webhook and spend an hour debugging.

Budget two weeks of awkward, unproductive fumbling before any of these feel natural. If you're expecting to install a subscription on Monday and have passive income by Friday, you'll quit on Wednesday.

## Where I'd start if I were beginning today

1. Pick one product you can make in a weekend. A template, a checklist, a short guide. Not a course.
2. Use Claude to research the niche and draft the content.
3. Use Midjourney for the cover.
4. List it on Gumroad at $9-$19.
5. Write three genuinely helpful posts on Reddit or a niche forum linking to it. Not spam. Actual answers to actual questions, with the product mentioned at the end.

Don't build the automation first. Don't build the website first. Sell one thing to one stranger. Then automate.

The AI tools are multipliers. They multiply whatever you bring to them. Bring a clear, small, finished product and they'll multiply your time. Bring a vague idea and they'll multiply your confusion.
