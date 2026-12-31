# AI workflows

# My AI Workflow for Automated Online Earnings

I used to spend Sunday nights manually rewriting product descriptions for three affiliate sites. It took four hours, and by the end I was too tired to check for typos. Now the same work runs without me touching it.

Here is the exact workflow I built, the tools I use, and what it actually costs.

## The setup

I use four tools connected in a linear chain:

1. **Google Sheets** – the intake queue where I paste raw product URLs.
2. **Make.com** – the automation glue that watches the sheet and moves data between apps.
3. **OpenAI API** – the language model that rewrites descriptions and pulls out bullet points.
4. **WordPress** – where the finished content publishes automatically.

I run this for about 50 products per week. The API costs roughly $12 per month. The Make.com plan is $9 per month. Total monthly overhead: under $25.

## The five-step workflow

**Step 1: Trigger**
A new row appears in the Google Sheet with a product URL and category. Make.com watches for that row and grabs the URL.

**Step 2: Scrape and enrich**
Make.com pulls the page title and meta description from the URL. If the page is blocked, the workflow pauses and flags the row in red so I can handle it manually.

**Step 3: AI rewrite**
The scraped text goes to the OpenAI API with a prompt I wrote once and saved as a template. It returns:
- A 150-word benefit-focused description
- Five short bullet points
- An SEO title under 60 characters

I instruct the model not to invent specs or prices. It follows that rule about 90% of the time.

**Step 4: Human checkpoint**
The output lands in an Airtable base with a status field set to "Draft." I open it, scan for hallucinations, and flip the status to "Approved." This takes about 90 seconds per item.

**Step 5: Publish and distribute**
Once approved, Make.com pushes the content to WordPress as a scheduled post. It also sends the affiliate link and title to my email newsletter draft in MailerLite, where I review the weekly batch before sending.

## What it actually does

Before this workflow, I published two reviews per week. Now I publish ten. My affiliate click-through rate did not magically double, but volume did. More indexed pages mean more long-tail search traffic, which means more passive clicks while I sleep.

The system earns its keep when I am not working. A post published at 2 a.m. can still capture a buyer searching at 6 a.m.

## The honest trade-off

The workflow is not set-and-forget. When a merchant changes their website structure, the scraper breaks and I get empty fields. I spend about 30 minutes per month fixing those breaks. If you hate troubleshooting APIs, this will frustrate you.

## Why it lasts

This is not built around a trending app or a loophole. It connects a spreadsheet, an API, and a publishing platform—tools that have existed for years and will continue to exist. The prompt matters more than the model, and the human checkpoint keeps quality from drifting.

If you have a repetitive content task that follows the same logic every time, it can probably be turned into a workflow like this. Start with one sheet, one prompt, and one destination. Add the rest only after the first piece publishes without you.
