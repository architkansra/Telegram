# AI tools for passive income

# How I Built a Small Passive-Income Stream With AI Tools (And the Part That Isn't Passive)

I spent six months trying to turn AI tools into something that paid me while I slept. The honest answer: it worked, but only after I stopped chasing "fully automated" and accepted a small, predictable amount of maintenance.

Here is the exact shape of what I built, what it costs, and where the automation breaks.

## The Product: A Narrow, Boring Niche

The first mistake I made was building something broad. "AI writing assistant" is a category with a hundred better-funded competitors. The thing that actually sold was a $29 template pack for freelance podcast editors: a set of prompt templates, a Notion workflow, and a short guide on turning raw transcripts into show notes in under 20 minutes.

Narrow wins because the buyer self-identifies instantly. A podcast editor does not need to be sold on the concept. They need to know the time savings and the output quality.

## The Stack

I kept the tooling deliberately cheap and replaceable:

- **Transcription:** a hosted speech-to-text API at roughly $0.006 per minute of audio
- **Drafting:** a large language model API for the show-note generation, about $0.02 per episode at my token usage
- **Delivery:** a static site on a free hosting tier, with Stripe Checkout handling payments
- **Fulfillment:** a webhook that emails a download link and adds the buyer to an email list
- **Analytics:** basic server logs plus UTM parameters in links

Total variable cost per sale: about $0.40 in API calls plus Stripe fees. Fixed cost: about $12 per month for email service and the domain.

## The Workflow I Actually Automated

1. **Customer buys.** Stripe fires a webhook.
2. **Webhook triggers a serverless function.** The function creates a row in a small database and sends a signed download link.
3. **Buyer gets an email** with the link, a quick-start video, and a support address.
4. **A scheduled job** checks for failed deliveries every hour and retries.
5. **Monthly:** I review support emails and add one new template based on the questions people actually ask.

Step 5 is the part that is not passive. It takes about four hours a month. That is the honest price of keeping the product alive.

## Numbers From a Typical Month

These are representative, not a guarantee:

- Traffic: ~1,400 unique visitors
- Conversion rate: ~2.1%
- Units sold: ~30
- Gross revenue: ~$870
- API and payment fees: ~$65
- Net before my time: ~$805

At four hours of maintenance, that is roughly $200 per hour of attention. That is the frame that makes it worthwhile for me.

## The Limitation I Hit

The model outputs drift. A prompt that produced clean show notes in month one started hallucinating sponsor reads by month four after I changed one upstream setting. I did not notice for eleven days because I was not running the product through my own workflow regularly.

The fix was boring: a weekly test run where I feed a known transcript through the system and diff the output against a saved expected result. That added 20 minutes to my month and caught two regressions since.

## What I Would Not Do Again

I would not build a product that requires the buyer to paste an API key into a spreadsheet. My first version did exactly that, and support tickets ate every Saturday for two months. The current version hides the API behind my own backend. The margin is smaller, but the support load dropped by about 80 percent.

## If You Want to Start

Pick a job you have done at least twenty times by hand. Write down the steps. Identify the three steps that are pure text transformation. Build a template product around those three steps, price it under $40, and sell it manually to ten people before you automate anything.

Automation before validation is just building a machine to sell something nobody wants.

The passive part comes later. The work comes first.
