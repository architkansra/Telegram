# AI tools for passive income

# AI Tools for Passive Income: What I Actually Run and What Broke

I want to be upfront about something: I don't believe in passive income. I believe in *front-loaded* income that later requires less attention. Every "passive" stream I've built cost me weeks of setup, broke at least once, and needed ongoing babysitting. If you're looking for a button you press once and money falls out forever, this article will disappoint you. If you want a realistic map of which AI tools actually shaved hours off that front-loaded work, keep reading.

I run three small streams right now: a digital product shop on Gumroad, a YouTube channel with AI voiceover, and a print-on-demand store on Etsy. Combined they clear roughly $1,200–$1,800/month after platform fees. Not life-changing, but it's real money that arrived while I was doing other things. Here's the stack behind each, and where the AI genuinely helped versus where it lied to me.

## Stream 1: Digital products (Gumroad)

I sell Notion templates, prompt packs, and a short ebook on AI workflows for freelancers. Gumroad handles delivery, payments, and VAT. My job is creation and traffic.

**Where AI helps:**
- **Claude** drafts the first version of every template's documentation and the sales page copy. I never publish its first draft. I treat it as a junior writer who doesn't know my audience: fast, verbose, and slightly generic. My edit pass usually cuts 30% of the words and adds two concrete examples from my own client work.
- **Midjourney** generates the cover images and preview mockups. I use a consistent style prompt I locked in months ago (`--style raw`, a fixed palette, specific aspect ratios). Consistency matters more than beauty here; buyers scroll fast.
- **Canva** for final polish and the carousel previews I post on social.

**Honest numbers:** A template pack takes me about 12 hours to build and list. It typically sells 3–8 copies in its first month at $19–$39, then trickles. My best performer is a prompt pack I made in 4 hours that has sold 90+ copies over time. The ratio of effort to return is wildly uneven, and I can't predict which product will be the winner. I build five expecting four to flop.

## Stream 2: YouTube with AI voiceover

This is the most "passive-ish" of the three, and also the most fragile. I make 8–12 minute explainers on software tutorials and AI workflows. No face, no voice of my own.

**The stack:**
- **Script:** I outline by hand, then have Claude expand each section. I rewrite the intro and outro myself every single time — those two minutes determine retention, and AI intros sound like AI intros.
- **Voice:** **ElevenLabs**. I cloned a voice I licensed from a voice actor on Fiverr (paid, commercial rights, written contract). Do not clone random YouTube voices. Besides being theft, it's how channels get nuked.
- **Visuals:** Screen recordings plus B-roll from a stock library. I tried fully AI-generated video and the watch time was abysmal; viewers click away when nothing real is on screen.
- **Thumbnails:** Midjourney, then text overlay in Canva. CTR moved from ~2.1% to ~4.6% after I stopped using AI-generated text in thumbnails and typed it manually.

**The honest limitation:** This stream demands the most ongoing work of the three. A video takes 6–10 hours end to end, and YouTube's algorithm rewards consistency. I publish once a week. Miss two weeks and the channel cools off for a month. "Passive" is a generous word.

## Stream 3: Print-on-demand (Etsy)

The lowest revenue, lowest effort, most honest example of "set it and forget it" I have. I sell wall art and digital downloads.

- **Midjourney** generates the art. I have a folder of 200+ images and upload 3–5 new listings per week in batches.
- **Printful** handles fulfillment and shipping for physical prints.
- **eRank** for keyword research on Etsy. I don't use AI for this; the data is the data.

**Reality check:** Margins are thin. A $24 poster nets me about $7 after Printful and Etsy fees. Most listings sell zero copies ever. I treat this as a lottery with cheap tickets, not a business. It earns $200–$400/month and I spend maybe 3 hours a week on it.

## The automation layer

The glue that makes any of this feel passive is **n8n** (self-hosted, free) for the boring plumbing:
- New Gumroad sale → append to a Google Sheet → Slack ping
- New YouTube upload → auto-post to two social accounts via Buffer
- Weekly digest email of revenue across all three platforms

I spent a weekend building these. They've run for months with maybe two interventions. This is the single highest-leverage time I've spent on "passive income" — not generating content, but removing the manual checking.

## What I stopped doing

- **AI-written blog posts for SEO.** I published 40 of them. Google indexed them, ranked nothing, and I quietly deleted them. They read like AI because they
