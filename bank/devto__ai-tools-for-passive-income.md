# AI tools for passive income

# How I Use AI Tools to Build Passive Income Streams

I sell three digital products on Gumroad. They bring in roughly $2,100 per month with fewer than five hours of maintenance per week. AI wrote the first drafts of my sales pages, generated the product images, and handles most of my customer FAQ responses. I did not build this overnight, and I do not rely on AI to run the business by itself.

Here is the stack and the process I use, broken down by the specific jobs each tool performs.

## 1. Product creation: AI writing and image generation

My main products are Notion templates and short PDF guides. I start every product in the same way.

**Writing:** I use Copy.ai to generate the initial outline and first draft of the guide text. I feed it a product description and target audience, then ask for a 1,500-word draft with specific section headers. The output usually needs a 60 percent rewrite. I replace vague claims with concrete steps, add screenshots, and insert my own voice. The final document lives in Google Docs before I export it as a PDF.

**Images:** For product mockups and social cards, I use Midjourney. I generate clean, flat-lay style images of a laptop or tablet with placeholder text, then overlay the real product title in Canva. A single product thumbnail takes about 15 minutes to produce, compared to the several hours it used to take me to stage photos manually.

**Code:** When a product includes a small calculator or spreadsheet tool, I use GitHub Copilot to write the JavaScript. I recently built a budget calculator embedded in a Notion page. Copilot wrote the form handler and validation logic in under ten minutes. I tested it locally, then pasted the snippet into an HTML embed block.

## 2. Sales and delivery: automation glue

I use Gumroad as the storefront because it handles file delivery, VAT, and payouts without requiring me to maintain a checkout page. The passive part comes from what happens after the sale.

I connect Gumroad to Make.com (formerly Integromat). When a purchase completes, Make triggers a sequence:

1. Add the customer to a MailerLite audience.
2. Send a welcome email with the download link.
3. Add a row to a Google Sheet that tracks revenue by product.
4. Slack me a notification so I know something sold.

I check the Google Sheet once a week. If a product’s conversion rate drops below 2 percent, I review the sales page copy and test a new headline.

## 3. Traffic: SEO content with AI assistance

Passive income needs passive traffic. I publish one tutorial article per week on my own site. Each article solves a specific problem related to my products, such as “How to track freelance expenses in Notion.”

I use Jasper to draft the article structure and write the introduction. I then write the body myself, including code snippets and step-by-step instructions. I optimize for one long-tail keyword per article using Ahrefs. After publishing, I set up an internal link to the relevant product page.

One article about expense tracking now brings in about 800 organic visits per month. Roughly 3 percent of those visitors click through to the product page, and about 1 percent buy. That single article generates roughly $180 per month in product sales.

## 4. Customer support: AI FAQ handling

The biggest maintenance drain used to be repetitive email questions. I built a simple FAQ page on my site and connected it to an AI chat widget trained on my product documentation and refund policy.

When a customer asks something covered in the docs, the bot answers instantly. If it cannot answer, it creates a ticket in my help desk. I respond to those tickets once per day, usually in under 15 minutes total.
