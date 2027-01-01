# Automation merch quote

# Automating Quote Merch Pins for Passive Sales

I run a print-on-demand shop that sells quote-based apparel and wall art, and Pinterest design pins drive most of my traffic. When I started, I made every pin by hand, uploaded each product individually, and scheduled pins one at a time. It took hours per week and did not scale. Now I use an automated pipeline that turns a text quote into a listed product and a scheduled Pinterest pin in under ten minutes.

Here is the exact workflow I use, with the tools and numbers I rely on.

## Step 1: Pick quotes that work as merchandise

I only use short quotes, usually under ten words. Long phrases get cramped on a mobile pin and look cluttered on a sweatshirt. I source quotes from public domain texts or write original one-liners in my niche. I keep a running list in a Google Sheet with three columns: quote, category, and target board.

A quote that performs well on Pinterest is specific rather than generic. "Stay wild" sells worse than "Adventure requires a packed bag and a bad map." Specificity gives the design a clear visual direction.

## Step 2: Design the pin template once

I build a single master template in Canva Pro at 1000 by 1500 pixels, the standard 2:3 vertical pin ratio. The layout stays the same for every quote:

- Background: solid color or subtle texture, hex code saved in my brand kit
- Typography: one bold headline font for the quote, one clean sans-serif for attribution
- Mockup: a product placeholder where the quote appears on a cream sweatshirt, matte poster, or ceramic mug
- Pin title overlay: a small text box at the bottom with the product name

I export the master as a Canva template link so I can duplicate it without rebuilding the layout. Changing only the quote text and swapping the mockup image takes about two minutes per design.

## Step 3: Create mockups in batch

I use Canva’s smart mockups or Placeit to place the quote on product images. I export each finished design as a PNG at 300 DPI. For a batch of 30 quotes, I spend roughly one hour on design and mockup generation. I name every file with the quote and product type, such as `packed-bag-quote-sweatshirt.png`, and save them to a dedicated Google Drive folder.

## Step 4: Connect the folder to production and publishing

I use Make (formerly Integromat) to watch that Google Drive folder. When a new PNG is added, the scenario does three things:

1. Uploads the design to Printful as a new product draft on my store
2. Sets the retail price, usually $28 for a sweatshirt and $18 for a poster
3. Creates a Pinterest pin draft through the Pinterest API, attaching the design image, a keyword-rich title, and a description that includes the quote and product type

I review each draft before it goes live. The automation handles file transfer and data entry, but I still write the pin description manually to make sure it sounds human.

## Step 5: Schedule pins to relevant boards

I pin each design to a topic-specific board, not a generic "Products" board. A quote about hiking goes to a hiking gear board; a quote about coffee goes to a morning routine board. I write descriptions that include the words someone might search, such as "quote sweatshirt" or "motivational wall art."

Pinterest favors fresh images, so I stagger the pins over two to three weeks instead of publishing them all on the same day. I use Tailwind’s interval scheduling, though the native Pinterest scheduler works the same way.

## The numbers
