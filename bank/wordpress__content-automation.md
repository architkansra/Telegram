# Content automation

# How I Automated 80% of My Content Production Without Losing Quality

I run a small niche site portfolio. For the first two years, I wrote every post by hand. That meant 12-15 hours a week on drafting, editing, formatting, and scheduling, and I still fell behind. Content automation changed that equation. Here is the exact system I use now, what it costs, and where it still breaks.

## What I Actually Automated

I did not automate "writing." I automated the scaffolding around writing. The stuff that eats time but does not require taste.

The breakdown of my week before automation:

- 6 hours writing first drafts
- 3 hours outlining and research
- 2 hours formatting in WordPress
- 1 hour scheduling and metadata
- 1.5 hours generating social snippets and email blurbs

After automation, the split looks like this:

- 4 hours on drafts (still manual, still the bottleneck)
- 45 minutes on outlines (AI-assisted, human-verified)
- 15 minutes formatting
- 5 minutes scheduling
- 0 minutes on social snippets (automated)

Total: roughly 5 hours instead of 13.5. That is the 80% I am talking about. The writing stayed human. Everything around it got delegated.

## My Stack

I keep the tool count low on purpose. Every new tool is a new failure point.

**Outlines and research briefs — ChatGPT with a custom GPT.** I built a custom GPT trained on my best-performing posts. I feed it a keyword, a target audience, and a desired word count. It returns an H2/H3 outline, a list of questions to answer, and three internal link targets from my existing content. I review and edit every outline. This takes about 10 minutes per post instead of 45.

**Drafting — still me.** I write the actual article. No AI draft generator. I tried Jasper and Claude for full drafts and the output always sounded like a LinkedIn post from 2019. My readers noticed. I stopped.

**Formatting — Make.com scenario.** When I paste a finished draft into a Google Doc with a specific tag, a Make.com automation triggers. It converts the doc to clean HTML, pulls the first image from a designated Drive folder, sets the featured image, and creates a WordPress draft with the title, slug, and meta description filled in. I review the draft, tweak the slug, and hit publish.

**Scheduling — WordPress native.** I batch-schedule on Sundays. Nothing fancy.

**Social snippets and email — Zapier + Buffer.** When a post goes live, Zapier sends the title and excerpt to Buffer with three pre-formatted variations: a tweet-length version, a LinkedIn version, and a short email blurb. Buffer queues them across the week. I review the queue once a week on Friday.

**Internal linking — Link Whisper.** After publishing, I run Link Whisper's suggestions and accept or reject each. About 60% acceptance rate. Takes 3 minutes per post.

## The Numbers

Monthly cost of the stack:

- ChatGPT Plus: $20
- Make.com Core plan: $9
- Zapier Starter: $19.99
- Buffer Essentials: $6
- Link Whisper: amortized at about $4/month on a one-time license

Total: roughly $59/month. Against the time saved — about 34 hours a month at my effective rate of $40/hour — that is $1,360 of recovered capacity. The ROI math is not close.

## The Honest Limitation

Here is where automation hurts me: voice drift.

When you automate scaffolding, you start thinking in templates. My outlines all follow the same shape now — problem, three solutions, numbers, limitation, CTA. That structure works, but I have caught myself writing posts that feel interchangeable. The automation did not make me lazy exactly, but it made my process efficient in a way that started flattening my voice.

My fix: one post per month written completely by hand with no outline, no automation, no template. Just a blank doc and a topic. Those posts are usually my best performers and they keep the rest of my content from feeling mechanical.

## What I Would Not Automate

Image creation. AI images still look wrong for my niche and the conversion rate on posts with them dropped 15% in my testing. I use Canva templates and swap photos from Unsplash.

Comment moderation. Automated moderation missed genuine reader questions and I lost subscribers because of it. I read every comment myself now. Takes 20 minutes a day. Worth it.

## The Takeaway

Automate the boring parts. Keep the parts that require judgment. Measure whether your readers can tell the difference. If they cannot, you automated too much.
