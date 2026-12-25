# AI tools for passive income

# How I Built a Small Passive Income Stream With AI Tools (And What Actually Worked)

I want to be upfront: this is not a "I made $50k in 30 days" story. It's the opposite. Over roughly a year of weekend work, I built a small portfolio of digital products that now brings in a few hundred dollars a month with almost no ongoing effort. The number is modest, but it's real, it's recurring, and it didn't require me to become a full-time creator.

This article is about the mechanics — which tools I used, in what order, and what I'd skip if I started again.

## The Model I Settled On

I tried three approaches before landing on one that stuck:

1. **Affiliate content sites** — too slow, too SEO-dependent, and the AI-generated articles needed so much editing they weren't passive.
2. **Print-on-demand** — fine, but margins are thin and design taste matters more than AI generation.
3. **Digital products + evergreen content** — this worked. Small, specific, well-documented assets (templates, prompt packs, starter kits) sold on a storefront, promoted by a handful of evergreen posts and a simple email sequence.

The reason #3 worked is that AI genuinely compresses the *production* cost, while the *value* comes from curation and documentation — things I can do once and sell forever.

## The Tool Stack

I kept this deliberately small. Every tool added is a tool that can break or change pricing.

- **Writing and structuring:** Claude and ChatGPT for first drafts of documentation, README files, and product descriptions. I never publish raw output — I treat it as a junior writer's draft.
- **Code and templates:** Cursor and GitHub Copilot for building the actual starter kits (small CLI tools, boilerplate repos, config files).
- **Visual assets:** Midjourney for cover images and mockups; Stable Diffusion locally when I need volume without per-image cost.
- **Automation:** n8n self-hosted for the glue — form submissions, email tagging, file delivery, license key generation.
- **Storefront:** Lemon Squeezy for payments, taxes, and delivery. Gumroad is fine too; I switched for the EU VAT handling.
- **Email:** Buttondown. Simple, cheap, does the one thing I need.

## The Workflow, Step by Step

**1. Pick a narrow problem.** Not "productivity templates." Something like "a Notion workspace for tracking freelance invoices with tax estimates." Narrow means you can finish it in a weekend and there's less competition.

**2. Build the asset.** The AI does the scaffolding; I do the judgment. For a code template, that means Copilot writes the boilerplate, I write the tests and the README. For a prompt pack, that means I write the 10 prompts that actually matter and use AI to format and document them.

**3. Document it obsessively.** This is the underrated step. A product with a good README sells for years. A product without one gets refund requests. I spend about 40% of total time here.

**4. Create the listing.** Cover image, three screenshots, a short demo video (Loom, 90 seconds), and a clear "who this is for / who it isn't for" section. The last part cuts refund rates dramatically.

**5. Set up delivery automation.** Buyer pays → Lemon Squeezy fires webhook → n8n generates a license key, tags the email in Buttondown, and sends the download link. Zero manual work after that.

**6. Publish evergreen content.** One or two posts on dev.to and a niche forum, plus a short YouTube walkthrough. No daily posting. Each piece of content links to the product. I aim for timeless tutorials, not news.

**7. Add an email sequence.** Five emails over two weeks: welcome, the "why I built this," a use-case story, a discount, then a "last call" that's honest about being automated. That sequence does more selling than the posts.

## What the Numbers Look Like

Across six products, my store averages between $200 and $400 a month. The top product carries about 60% of that. I spend roughly two hours a month maintaining things — replying to the occasional question, fixing a broken link, updating a screenshot.

The honest math: about 120 hours of upfront work for a stream that now pays a few hundred dollars a month. That's not life-changing money. It's "covers my tooling and a bit extra" money. But it's recurring, and the marginal hour is close to zero.

## What Didn't Work

- **Selling AI-generated content directly.** Prompt packs of "1000 ChatGPT prompts" are a race to the bottom. Everyone has them, nobody values them, refund rates are high.
- **Chasing trends.** A product
