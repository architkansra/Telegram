# AI tools for passive income

# Building a Hands-Off Content Pipeline with AI Tools

I run a small digital-product side business that earns between $400 and $900 per month with about two hours of weekly maintenance. The system relies on a chain of AI tools and automation services that move an idea from a spreadsheet to a paid download without me writing every line by hand.

Here is exactly how it is built, what it costs, and where it breaks down.

## The stack I use

- **Airtable**: holds the product backlog, draft copy, and pricing.
- **OpenAI API**: drafts product descriptions, blog posts, and email sequences.
- **Make.com**: watches Airtable for new records and pushes content to other apps.
- **Midjourney**: creates cover images and social graphics.
- **Canva**: assembles final PDF lead magnets using templates.
- **Gumroad**: hosts digital files and processes payments.
- **WordPress**: publishes blog posts that drive search traffic.

Monthly tool costs run roughly $35 to $55, not including payment processing fees.

## The workflow, step by step

**Step 1: Log the idea in Airtable**
I keep a base with four columns: topic, target keyword, product type (template, checklist, or guide), and status. When I mark a record as "ready to build," the automation starts.

**Step 2: Generate the copy**
A Make scenario sends the topic and keyword to the OpenAI API with a prompt that asks for a 1,200-word blog post, a 300-word product description, and a five-email welcome sequence. I paste the output into a Google Doc, edit for tone, and save the final text back to Airtable.

**Step 3: Make the visuals**
I run the product title through Midjourney to get a cover image, then import that image into a Canva template sized for Gumroad. I build a 5- to 10-page PDF, export it, and upload it to Gumroad as the purchasable file.

**Step 4: List the product**
In Gumroad, I set the price (usually $9 to $29), paste the AI-drafted description, attach the PDF, and enable the "deliver via email" setting. Gumroad handles checkout, tax, and file delivery automatically.

**Step 5: Publish and distribute**
Make pushes the blog post to WordPress through the REST API. Another scenario posts the cover image and a short caption to Twitter and LinkedIn. The whole chain takes about 20 minutes per product once the templates are set.

## What the numbers look like

After the initial setup—about 40 hours of configuring APIs, writing prompts, and designing templates—I publish one new product every four to six weeks. Each product generates between $50 and $200 in its first three months, mostly from search traffic and a small email list. The older products keep selling with no additional work, which is where the passive portion actually happens.

## The honest trade-off

The pipeline is not set-and-forget. AI drafts need editing, API costs increase as volume grows, and Gumroad can change its fee structure or terms at any time. I spend roughly two hours each week checking links, updating product descriptions, and monitoring payment disputes. If you expect completely passive income from day one, this is not it. The passivity comes after the front-loaded work is done.
