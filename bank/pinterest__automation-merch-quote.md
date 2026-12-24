# Automation merch quote

# How I Automate Merch Quotes for Pinterest Design Pins

I used to quote custom merch orders one by one. A customer would click a Pinterest pin, send me a message, and I would manually check blank garment costs, add my markup, calculate shipping, and email a PDF quote. Each quote took twenty minutes. During a busy month, that was ten hours of admin just to say how much a T-shirt costs.

I built an automated system instead. Here is how it works, the tools I use, and where it still needs me.

## The setup

I run a print-on-demand merch store. Most of my traffic comes from Pinterest design pins—vertical images with bold text overlays that link to a quote request page. The pin does the selling; the automation handles the pricing.

My stack:

- **Google Sheets** for the pricing engine. Columns list base costs (blank tee $5.50, hoodie $18.00, mug $4.20), markup multiplier (2.2x), and shipping tiers by order weight.
- **Tally** for the customer quote form. It collects garment type, quantity, design complexity, and shipping zip code.
- **Make** (formerly Integromat) to connect the form to the sheet. When a customer submits the form, Make pulls the matching base cost, applies the markup, adds shipping, and generates a quote total.
- **Google Docs + Automate.io** to turn that total into a branded PDF quote and email it to the customer automatically.
- **Canva** for the Pinterest pin design. I use a 1000 x 1500 px canvas (2:3 aspect ratio), place the offer text in the upper third, and add a clear call-to-action button graphic pointing to the quote form.

## The workflow

1. I design a Pinterest pin in Canva featuring a specific merch category, such as "Custom embroidered hoodies" or "Bulk event T-shirts."
2. The pin links to a landing page with the Tally quote form embedded.
3. A visitor fills out the form and hits submit.
4. Make receives the submission, looks up the base cost in Google Sheets, calculates the retail price, and triggers the PDF generator.
5. The customer receives the quote PDF within ninety seconds of submitting.
6. I review the sheet once a week to approve orders and send production files to the print provider.

## Numbers that matter

- Blank garment base cost: $5.50 to $18.00 depending on item.
- Markup multiplier: 2.2x, which lands me around a 35 percent margin after shipping.
- Quote turnaround: under ninety seconds, versus twenty minutes manually.
- Pin dimensions: 1000 x 1500 px
