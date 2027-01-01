# AI tools for passive income

# Building a Passive Income System With AI Tools

I use AI tools to ship small digital products without hiring contractors. My stack handles drafting, design, delivery, and basic support. The revenue is modest but recurring, and the maintenance takes a few hours a month.

## The tools I actually use

- **Writing and structuring:** Claude via API and GPT-4. I draft product outlines, long-form content, and email sequences in Markdown.
- **Visuals:** Midjourney for cover images and simple illustrations. I keep a consistent style by saving prompt templates in a Notion database.
- **Automation:** Make.com connects Gumroad to my email list and Notion. When a purchase happens, Make triggers a welcome email and adds the customer to a tracking sheet.
- **Payments and delivery:** Gumroad hosts the files and handles checkout. I upload PDFs, Notion templates, or lightweight Python scripts directly.
- **Voice:** ElevenLabs for short audio versions of written guides. I generate MP3s once and attach them as bonuses.

## My repeatable workflow

**Step 1: Pick a narrow problem.**  
I choose one specific task developers repeat often—automating a CSV cleanup, setting up a GitHub Actions workflow, or documenting an API. Narrow topics sell better than broad courses.

**Step 2: Draft the product with AI.**  
I prompt the model to create an outline first, then expand each section. I write the code examples myself and paste them into the draft. AI writes the explanatory text; I verify every code block by running it.

**Step 3: Design and package.**  
I generate a cover image, export the Markdown to PDF, and bundle everything into a ZIP file. Total production time is usually 10 to 15 hours per product.

**Step 4: Set up the sales page.**  
I write the copy using AI for the first draft, then rewrite it to sound like me. I list the price at $19 or $29 and publish on Gumroad.

**Step 5: Automate delivery.**  
In Make.com, I map the Gumroad webhook to: send a delivery email, log the sale in Airtable, and tag the buyer in my newsletter tool. After the first sale, the system runs without me.

**Step 6: Maintain with AI-assisted support.**  
When customers email questions, I draft replies with AI and edit them before sending. Common questions get saved as canned responses.

## What the numbers look like

I have four products live. Each one earns between $200 and $400 per month, depending on how much organic search traffic the landing page captures. My highest earner brings in roughly $450 monthly with almost no upkeep. Combined, this covers my server bills and a few software subscriptions.

I spend about five hours a month on maintenance: updating a dependency version in a code sample, refreshing a cover image, or answering support emails.

## The honest limitation

AI can draft the product, but it cannot build an audience for you. You still need a place where people discover your landing page—whether that is a blog, a GitHub repository with good README SEO, or a newsletter. Without existing traffic, even a well-made product will sit at zero sales. The trade-off is front-loaded work: nothing is passive until the first few sales prove the demand.

If you are already writing technical content, adding AI to your production pipeline is the lowest-risk way to turn those articles into sellable assets. Start with one product, automate the delivery, and let the system run while you build the next one.
