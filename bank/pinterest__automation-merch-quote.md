# Automation merch quote

# How I Automate Merch Quotes for Print-on-Demand Success

When a customer requests a custom quote for a hoodie design, I don't manually calculate costs or draft emails. My system handles it in 12 minutes flat, freeing me to focus on scaling. Here's exactly how I do it without relying on fleeting trends:

I built a Google Sheet that tracks base pricing for all products: t-shirts start at $18.00, hoodies at $32.00, and mugs at $12.00. This sheet connects via Zapier to my Printful account. When a customer submits a request through a simple Google Form (asking for product type, color, and quantity), Zapier instantly pulls the data, calculates totals using formulas like `=IF(B2="hoodie", 32.00*C2, 18.00*C2)`, and generates a PDF quote with product images. I send this via Gmail through another Zapier step — no manual typing required.

The results are concrete: I process 65+ quotes weekly with this system, up from 25 manually. My error rate dropped to 2% from 15%, and I save 9 hours monthly. The PDFs include all necessary details: product mockups, pricing breakdowns, and payment links.

One limitation I accept: complex requests with multiple product variants (like a hoodie with three color options) require manual adjustment. For those 5-10% of quotes, I spend 8-10 extra minutes verifying calculations in the sheet. But for standard orders, this automation is non-negotiable — it’s why I can fulfill 10 orders before lunch while others are still drafting quotes.
