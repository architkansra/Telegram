# Content automation

# Building a Content Automation Stack That Doesn't Embarrass You

I run content operations for a portfolio of niche sites, and three years ago I spent roughly 14 hours a week just moving text from a doc into a CMS, attaching images, filling meta fields, and scheduling. That number is now closer to 90 minutes, and the output is higher. The difference is not a single magic tool. It's a stack of small automations glued together, each one doing one thing, and a boring editorial checklist at the end that catches the mistakes the machines make.

Here's how I build the pipeline.

## The core pipeline: four stages, four tools

1. **Draft generation.** I write briefs in Notion with a fixed template: target keyword, search intent, audience, required H2s, 3 internal links, 1 external citation. Those briefs feed into Make.com, which sends the structured payload to the OpenAI API with a system prompt that includes my voice guidelines and a banned-word list. Output lands back in Notion as a draft page. Cost: about $0.04 per 1,500-word post at current API pricing.

2. **Editorial pass.** A human (me, or a contractor) reads every draft. This is non-negotiable. I give it 8 minutes per post: check claims, verify the one statistic, fix the intro, cut the filler. Roughly 40% of drafts need one rewrite of the opening paragraph. The rest just need tightening.

3. **Publishing.** A Make.com scenario watches a Notion database property called "Ready." When it flips to true, it creates the WordPress post via REST API, uploads the featured image from a Cloudinary URL, fills Yoast fields, and sets status to draft — never auto-publish. I review in the WP preview, then hit publish manually. That manual click is the last quality gate.

4. **Distribution.** On publish, a webhook fires a Make.com scenario that spins the post into: a LinkedIn text post, a Twitter thread (6 tweets), an email newsletter section, and a Pinterest pin with the featured image. Each variant uses its own prompt with channel-specific length and tone constraints.

## The numbers that matter

- Time saved per post: ~3 hours → ~25 minutes (including editorial)
- Cost per post: ~$0.35 in API + tooling, amortized
- Publish cadence: from 2/week to 12/week across four sites
- Error rate caught at final review: ~1 in 8 posts has a hallucinated stat or broken internal link

That last number is why I never auto-publish. The machines are fast and confident and occasionally wrong about a product price or a feature that doesn't exist. One wrong price in an affiliate post costs more than the automation saves.

## The honest limitation

The stack has a ceiling: voice. The generated drafts are competent and consistent, but they read like a smart intern, not like me. My best-performing posts are the ones where I rewrote the intro and added one personal anecdote — the one about the 14 hours, for example. Automation scales volume. It does not scale taste. If your niche rewards a distinct personality, plan to keep a human in the loop on every single piece, or accept that you're trading brand for throughput.

## Where to start if you're new

Don't build all four stages at once. Start with stage 3 only: auto-create WordPress drafts from a Notion database via Make.com. That alone saves an hour a week and teaches you how the APIs behave. Add stage 1 once your prompts are stable. Add stage 4 last — distribution amplifies mistakes as fast as it amplifies good content, and you'll want the pipeline trustworthy before you broadcast it.

The tooling changes every six months. The principle doesn't: automate the boring parts, protect the parts that require judgment, and always keep a human finger on the publish button.
