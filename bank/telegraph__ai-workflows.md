# AI workflows

# My AI Workflow for Automated Online Earnings

I used to spend Sunday afternoons copying product details from supplier websites into a spreadsheet, then rewriting each description by hand for my store. It took four hours, and I still missed typos. Now the same batch takes twenty minutes, and I never touch the first draft.

Here is the exact workflow I run, with the tools and numbers I use.

## Step 1: Capture the source data

I maintain a simple table in Airtable with three columns: Product URL, Supplier Name, and Status. When I find a new item to sell, I paste the URL and set the status to "Pending." That table is the trigger for everything else.

I use an automation platform—specifically Make—to watch that table. Whenever a row is marked "Pending," the scenario starts automatically. I process about fifty products per batch, and the platform costs me $29 per month at the tier I use.

## Step 2: Extract the facts

The automation sends the product URL to a scraping module that pulls the page text. I then feed that text into a large-language-model API with a prompt that asks for only the structured facts: dimensions, materials, weight, warranty terms, and compatibility notes. I tell it to return clean bullet points and to mark anything it cannot confirm as "unverified."

This costs roughly $0.02 per product in API fees. For fifty products, that is about one dollar.

## Step 3: Rewrite in my brand voice

Next, I send those extracted facts to a second AI prompt. The instructions are specific: write a 150-word product description, lead with the primary benefit, use short paragraphs, avoid hype words like "revolutionary," and include a one-sentence call to action. I also paste examples of three descriptions I wrote myself so the model matches my tone.

The output lands back in Airtable in a field called "AI Draft."

## Step 4: Review and publish

I do not let the AI publish directly. I open Airtable once a day, scan the queue, and make edits. Most drafts need only small changes—usually fixing a measurement or tightening a sentence. Once I approve a row, the automation pushes the final text to my store’s content management system and updates the status to "Published."

## The numbers behind it

Before this workflow, I spent four hours every week on copy. Now I spend about twenty minutes reviewing drafts, plus the initial two minutes it takes to paste a URL into Airtable. Over a month, that is roughly fifteen hours saved. My store now adds ten to fifteen new listings per week without me writing them from scratch.

## The honest limitation

The trade-off is that I still have to read every description before it goes live. The AI sometimes invents a feature or misses an important compatibility note, and I am the one responsible if a customer buys something based on a wrong detail. Automation handles the volume, but it does not remove my accountability.
