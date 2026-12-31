# AI tools for passive income

# Building Passive Income Streams with AI Tools: What Actually Worked for Me

I spent about eighteen months treating AI tools as a side-project lab, and the honest answer is that most of the things I tried made zero dollars. Three of them didn't. This is the write-up of those three, including the parts that were annoying.

## What "passive" actually means here

Nothing I built runs on autopilot. "Passive" in my vocabulary means *asynchronous*: work that compounds while I sleep, not work that disappears. Each stream below took front-loaded effort, and each one has a maintenance floor of roughly two to five hours a week. If you're expecting to type a prompt and wake up rich, close the tab.

## The stack I converged on

I stopped chasing new tools and settled on a small set:

- **Claude** for long-form drafting and code review
- **ChatGPT** for quick transforms, regex, and brainstorming
- **n8n** (self-hosted) for automation glue
- **Gumroad** for digital product delivery and payments
- **Stripe** for anything subscription-shaped
- **Ahrefs** for keyword research
- **Surfer SEO** for on-page structure

The rule I adopted: one tool per job, and I only add a new one when an existing one fails at a specific task.

## Stream 1: A small SEO content site (~$340/month)

I built a niche site in a topic I actually know (home networking). Workflow:

1. Used Ahrefs to find keywords with difficulty under 20 and search volume between 200 and 1,500.
2. Outlined each article by hand. This is the step I refused to automate, because the outline is where the expertise lives.
3. Drafted with Claude using a strict prompt that included my outline, target keyword, and a style guide I keep in a text file.
4. Ran the draft through Surfer for structure, then edited by hand for facts, internal links, and anything that sounded like a robot wrote it.
5. Published two posts a week for four months.

After about nine months, organic traffic settled into a band that converts to roughly $340/month in display ads plus a small amount of affiliate revenue. The curve was slow and boring, which is exactly why it worked.

## Stream 2: A digital product template (~$120/month)

I packaged a Notion-based project tracker that I'd already built for myself, wrote documentation, and listed it on Gumroad at $19. AI entered the picture in three places:

- I used ChatGPT to generate ten variations of the listing copy, then A/B tested the two I liked most.
- I used Claude to draft the help docs and FAQ, which I then rewrote in my own voice.
- I used n8n to automate delivery emails, license-key generation, and a monthly "what's new" update to buyers.

Revenue is small and lumpy: some months $40, some months $200. It's the lowest-effort stream to maintain, about one hour a month.

## Stream 3: A micro-SaaS utility (~$780/month)

This is the one with real numbers. I built a tiny API that does one thing: it takes a messy CSV of customer data and returns a cleaned, normalized version. Target user: small e-commerce operators who export from Shopify and import into whatever CRM they're using.

Build details:

- Backend in Python (FastAPI), deployed on a cheap VPS.
- Claude wrote the first pass of the cleaning heuristics. I reviewed every line and rewrote the edge cases by hand, because customer data is where AI gets confidently wrong.
- Stripe handles subscriptions at $29/month.
- n8n runs the onboarding email sequence and dunning.

It took about six weeks of evenings to ship v1, and three more months to reach the current revenue level. Churn is the real enemy here: I lose roughly two customers a month, so growth is mostly about replacing churn plus a little net gain.

## The honest limitation

AI is genuinely good at the *mechanical* parts: drafting, transforming, classifying, generating variations. It is not good at the *judgment* parts: deciding what to build, knowing which keyword is worth targeting, recognizing when a customer's data is subtly broken. Every dollar above came from me spending hours on judgment and letting AI handle the typing.

There's also a plateau problem. Stream 1's traffic flattened after month twelve. Stream 3's growth slowed when I stopped doing outreach. AI doesn't fix distribution. If you build and wait, you'll wait a long time.

## If you're starting from zero

Pick one stream, not three. My recommendation for a developer: build the micro-SaaS, because you already have the skill, and the marginal cost of shipping is low. Use AI to cut the writing and boilerplate time, not to replace the design decisions. Keep a spreadsheet of hours spent and dollars earned from day one. The ratio is humbling, and it's the most useful number you'll track.

Start small, measure honestly, and treat AI as a faster keyboard rather than a business partner. That framing has been the difference between the projects that paid me and the ones that didn't.
