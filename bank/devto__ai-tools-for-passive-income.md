# AI tools for passive income

# The AI Tool Stack I Use to Build Passive Income on Weekends

I make roughly $1,200 a month from digital products I barely touch after launch. That number is not life-changing, but it covers groceries and exists because of a repeatable workflow built around a small set of AI tools. I still have a day job, so every step has to survive a two-hour Saturday session.

Here is the exact system, including the parts that failed before they worked.

## The core idea: sell small, boring assets

My first mistake was trying to build a "course." Courses demand constant updates, community moderation, and launch energy. My second mistake was chasing trending niches. What actually worked was selling small, specific assets to a narrow audience: Notion templates, prompt packs, short checklists, and tiny automations.

The test I use before building anything: can I describe the buyer in one sentence, and can I deliver the value in under 30 minutes of their time? If either answer is no, I drop the idea.

## Tool 1: Claude for drafting and product text

I use Claude as the writing engine, but never as the publisher. My workflow:

1. I paste a rough outline with bullet points and the target buyer.
2. I ask for three versions of the product description, each with a different angle: practical, aspirational, and skeptical.
3. I pick the skeptical one and rewrite it in my own voice.
4. I generate a FAQ by asking "what would a buyer hesitate about before paying $19?"

The skeptical draft matters. AI defaults to enthusiastic marketing copy, and enthusiastic copy converts worse than copy that names the trade-offs. For a $29 prompt pack, the skeptical version outperformed the enthusiastic version by about 40% in clicks on my landing page.

## Tool 2: Midjourney for covers and previews

A digital product with a generic cover sells like a book with no spine. I use Midjourney to generate cover images and three preview mockups. My prompt structure is boring and specific:

- Subject: "minimalist notebook cover, soft gray, single icon"
- Aspect ratio: 4:5 for covers, 16:9 for previews
- Style keywords: "flat design, no gradients, high contrast"

I batch 20 images in one session, pick 4, and reuse the visual language across every product so the catalog looks like one brand. Consistency does more for trust than any single pretty image.

## Tool 3: ElevenLabs for audio add-ons

Some buyers prefer listening. For products that include a short guide, I generate an audio version with ElevenLabs. A 2,000-word guide becomes a 12-minute audio file. I price the audio bundle $5 higher than the text-only version.

The honest catch: voice cloning sounds impressive in demos and slightly uncanny in long sessions. I keep audio under 15 minutes and disclose that it is AI-narrated. Disclosure reduced refund requests to zero, where undisclosed audio had a 6% refund rate.

## Tool 4: n8n for delivery and follow-up

Manual fulfillment kills passive income. I run n8n on a cheap VPS and handle the entire post-purchase flow:

- Stripe webhook triggers the workflow
- Customer gets an email with download links via Resend
- After 7 days, a follow-up asks for a review and offers a related product at 20% off
- Reviews get posted to a Notion database I check weekly

Setup took about six hours the first time and now runs untouched. The only maintenance is renewing the VPS annually.

## Tool 5: Gumroad for storefront and tax handling

I sell on Gumroad because it handles VAT and sales tax, which I refuse to learn. The fee is 10% plus payment processing. That is steep, but for a side project the time saved on compliance is worth more than the fee. I revisit this decision only when monthly revenue crosses $3,000, which has not happened yet.

## The numbers that actually matter

Here is a realistic month from my catalog of 11 products:

- Traffic: about 1,800 unique visitors, mostly from Pinterest pins and one evergreen blog post
- Conversion rate: 1.4% on the storefront
- Average order value: $24
- Gross revenue: ~$600
- Platform fees and processing: ~$95
- Net: ~$500

Then I add a second income layer: affiliate links inside the products themselves. A Notion template that recommends a specific backup tool earns roughly $200 a month in commissions. That layer is the part I would keep if I dropped everything else.

## The workflow in one paragraph

Saturday morning: research one buyer problem, sketch the asset. Saturday afternoon: draft with Claude, design with Midjourney, build the product. Sunday: write the listing, set up the n8n flow, publish to Gumroad. Monday onward: nothing. If a product makes no sales in 60 days, I either rewrite the listing or archive it.

## The honest limitation

AI makes creation cheap, which means your product is competing with hundreds of similar products made the same weekend.
