# Automation merch quote

# How I Automate Quote Merchandise for Pinterest Sales

I run a print-on-demand shop that sells quote-based T-shirts, mugs, and tote bags. I do not design every Pinterest pin by hand. Instead, I built a repeatable loop that turns a single text quote into a product listing and a vertical Pinterest pin without reopening a design file each time.

Here is the exact system I use.

## 1. Build a quote library

I keep a spreadsheet with three columns: quote text, source, and category. I only use quotes that are under ten words. Short text reads better on mobile Pinterest screens and fits inside a product mockup without wrapping awkwardly. I source public-domain phrases or write my own original lines. I never use copyrighted song lyrics or trademarked slogans.

## 2. Lock one master template

I design a single master file in Canva at 1000 by 1500 pixels, which is the standard 2:3 vertical ratio for Pinterest pins. The template contains:

- A placeholder text box for the quote
- One font pairing (a bold display font for the quote, a clean sans-serif for attribution)
- A fixed color palette of five background options
- A transparent area at the bottom where a product mockup will sit

Once the template is finished, I duplicate it for every new quote. I do not start from a blank canvas.

## 3. Batch the designs

Using Canva’s Bulk Create tool, I upload my spreadsheet and map the quote column to the text placeholder. The tool generates fifty design variations in one batch. I export them as PNG files at 300 DPI. If I need more control, I run a simple Python script with Pillow to swap text into the same template and save numbered files.

This step takes about forty minutes for one hundred designs. Doing the same work manually used to take me roughly eight hours.

## 4. Create product mockups

I upload the exported designs to Printify and pair each one with a base product. My standard markup is:

- Base product cost: $11.50 to $15.00 depending on the item
- My profit target: $7.00 to $9.00
- Retail price: $19.99 to $24.99

Printify syncs directly to my Etsy shop, so the listing goes live with inventory and pricing handled automatically. I write one product description template and swap in the quote title and category tags.

## 5. Make the Pinterest pin

I take the best-performing product mockup and place it inside the bottom third of my master Pinterest template. The top two-thirds show the quote on a solid background or simple gradient. The pin links directly to the product listing.

I schedule pins using Tailwind, spacing them across different boards. I do not pin every product; I select the top twenty designs from each batch and promote only those.

## 6. Track what moves

I check the Etsy stats and Pinterest outbound clicks once a week. Designs that generate clicks but no sales get their price lowered by one dollar. Designs with zero clicks after thirty days get unpinned and archived.

## The honest limitation

The trade-off is visual sameness. Because every design runs off the same template, the shop can start to look repetitive. Conversion rates drop if I do not manually refresh the best-selling quotes with new layouts or seasonal color changes every few months. Automation handles volume; it does not replace the need for occasional creative direction.
