# AI tools for passive income

# Building a Hands-Off Digital Product With AI Tools

I sell a Notion workspace template for freelance developers. It nets between $150 and $300 per month, and I did not write most of the sales copy myself. The entire system runs on a handful of AI tools connected to a payment processor and a file host. Here is how I built it, what it actually earns, and where it still requires my attention.

## The stack I use

- **Writing:** a general-purpose LLM for drafting product descriptions, email sequences, and help documentation.
- **Images:** Midjourney for the preview graphics and social cards.
- **Automation:** Make (formerly Integromat) to move data between the store, the email list, and the delivery page.
- **Payments and delivery:** Gumroad for checkout and file distribution.
- **Traffic:** a simple three-page website with search-optimized articles that link to the product.

I chose Gumroad because it handles VAT collection and file hosting without requiring me to maintain a server. Make handles the post-purchase logic: when a sale completes, it adds the buyer to a MailerLite sequence and tags them in a Google Sheet for my own records.

## The build process

Step one was picking a narrow product. I did not try to build "an AI business." I built one template that solves one problem: tracking billable hours, client deliverables, and invoice status inside Notion. Narrow products convert better than broad ones because the search intent is obvious.

Step two was drafting the product itself. I used the LLM to write the onboarding guide inside the template, the FAQ section, and the five-email nurture sequence that goes out after purchase. I then rewrote about 70 percent of it. AI gives me a structure and rough phrasing, but it does not know my voice or the specific complaints my target customers have. The final copy sounds like me because I edited every paragraph.

Step three was the visual layer. I generated four preview images in Midjourney: a clean dashboard view, a mobile screenshot, a dark-mode variant, and a social card. I spent roughly two hours iterating on prompts until the lighting and typography matched the Notion aesthetic I wanted.

Step four was the storefront. I wrote a landing page with three sections: the problem, what the template includes, and the price. I listed it at $19. Gumroad handles the checkout page, so my website only needs a "Buy" button that links out.

Step five was automation. I set up a Make scenario that triggers on a successful Gumroad sale. It creates a row in Google Sheets, sends a welcome email through MailerLite, and pings me in Slack so I know a sale happened without logging into Gumroad.

## What it actually earns

In the first full month after launch, the template sold eight copies. That was $152 in revenue for roughly twelve hours of total build time. The second month it sold four copies. Now it averages three to five sales per month with almost no maintenance. The traffic comes almost entirely from two long-form articles I wrote about freelance finances. Those articles rank for specific phrases like "Notion invoice tracker for freelancers" and bring in visitors who are already looking for the kind of tool I sell.

I do not run ads. I do not post daily on social media. The product sits there, and people find it through search.

## The honest limitation

AI can build the product and the sales page, but it will not find customers for you. I still spend about two hours every month refreshing the two traffic articles, checking internal links, and answering the occasional support email. If I stop maintaining those pages, sales taper off after roughly sixty days. The income is passive relative to client work, but it is not passive relative to doing nothing.

If you
