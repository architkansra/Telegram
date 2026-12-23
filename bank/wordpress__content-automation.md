# Content automation

# The Content Automation Stack I Actually Use (And Where It Breaks)

I spent three years manually repurposing every blog post into five formats across four channels, and it consumed roughly 14 hours a week. Then I automated it. The honest truth is that automation saved me about 9 of those hours — not all 14 — and the 5 hours I still spend are the ones that actually matter. Here's the exact setup, the numbers, and where it falls apart.

## What I Automated (And What I Refused To)

I drew a hard line: anything that requires judgment, voice, or taste stays manual. Everything else is fair game.

**Automated:**
- RSS-to-email newsletter drafts
- Social media caption generation from blog posts
- Image resizing and compression for multiple platforms
- Internal linking suggestions
- Content calendar population
- Cross-posting to secondary platforms

**Kept manual:**
- The original article (always)
- Final approval on every scheduled post
- Reply and engagement on social channels
- Any post mentioning a specific person or brand

That last point matters more than people think. Automated mentions of real humans without review is how you get cancellation emails at 2 a.m.

## The Stack

I didn't buy into one mega-platform. I wired together four tools, each doing one job:

1. **Make.com** for orchestration (the glue between everything)
2. **WordPress** as the single source of truth
3. **Buffer** for social scheduling
4. **ConvertKit** for email

Total cost: about $74/month. Cheaper than one freelance hour.

## The Workflow, Step by Step

**Step 1: Publish the anchor post in WordPress.**

Everything downstream triggers from the publish event. I use a webhook fired by a WordPress plugin that sends the full post HTML, title, slug, and featured image URL to Make.

**Step 2: Make extracts and routes.**

In Make, I have a scenario that:
- Strips HTML tags to get clean text
- Splits the text into chunks of roughly 280 characters for Twitter, 600 for LinkedIn, 150 for Instagram captions
- Generates 3 caption variants per platform using a prompt template I wrote myself (not a generic "summarize this" prompt — it includes my tone rules, banned words, and a hard requirement to include a question at the end)

**Step 3: Image pipeline.**

The featured image gets sent to Cloudinary via URL. Make requests three sizes: 1200x630 (Open Graph), 1080x1080 (Instagram), 1600x900 (LinkedIn). These are returned as URLs and attached to the social drafts.

**Step 4: Drafts land in Buffer, not live.**

This is the critical decision. Nothing publishes automatically. Drafts sit in Buffer with a suggested schedule based on my best-performing time slots (Tuesday 9 a.m. and Thursday 2 p.m. in my audience's timezone). I approve or reject each one in a 15-minute batch on Sunday mornings.

**Step 5: Newsletter draft in ConvertKit.**

Make creates a broadcast draft in ConvertKit with the post excerpt, a "read more" link, and a single call-to-action. I edit the subject line manually every time. Subject lines are the one thing I will not delegate.

**Step 6: Internal linking sweep.**

A separate Make scenario runs weekly. It pulls all posts published in the last 7 days, searches WordPress for posts containing related keywords, and emails me a list of 5 suggested internal links per new post. I click to approve. This alone added about 22% to my site's average pages-per-session.

## The Numbers After 8 Months

- Time on content distribution: 14 hrs/week → 5 hrs/week
- Posts published per month: 4 → 9
- Social engagement rate: roughly unchanged (slight dip on Twitter, up on LinkedIn)
- Newsletter open rate: 31% → 34% (because I started writing subject lines by hand, ironically)
- One incident: an automated LinkedIn post went out with a broken image URL because Cloudinary rate-limited me. Caught it in 40 minutes. Still embarrassing.

## The Honest Trade-Off

Automation made my content more consistent but slightly more sterile. The social captions are good. They are not great. They never have the offhand observation or the specific detail that comes from actually sitting with a post for an hour. I can feel the difference in engagement quality — comments got shorter, more generic. "Great post!" instead of a real question.

My fix, which I'm still testing: I manually rewrite one caption per week — the one for my best-performing platform — and let the automated versions handle the rest. It's a 20-minute investment that seems to anchor the rest of the week's tone.

## Where I'd Start If I Were You

Don't build the whole thing at once. Start with Step 4 alone: auto-scheduling drafts (not auto-publishing) from a single source. Get comfortable reviewing before you automate anything else. The biggest mistake I see is people automating publishing before they've proven the drafts are good. You can't quality-check at scale what you haven't quality-checked by hand.

The goal was never zero human touch. It was zero wasted human touch.
