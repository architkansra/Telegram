# Automation merch quote

# Automating Quote Merchandise for Pinterest

I run a print-on-demand shop that sells quote-based apparel and wall art. My traffic comes almost entirely from Pinterest design pins, and the fulfillment chain runs without me touching each order. Here is the exact system I use.

## The product setup

I sell merchandise built around short text quotes—typography on t-shirts, tote bags, and posters. I do not hold inventory. When a customer buys, a print-on-demand partner handles production and shipping. I use Printful connected to an Etsy shop, though Printify and Shopify work the same way.

Each design starts as a 4500 by 5400 pixel PNG at 300 DPI. That single file covers most apparel placements. For Pinterest pins, I export a separate 1000 by 1500 pixel image with the quote centered and a direct link to the product listing.

## The automation flow

I keep a master spreadsheet with four columns: quote text, font pair, hex color code, and product URL. A design script pulls rows from that sheet and renders finished images in Canva using bulk-create. I upload the resulting pin images to Tailwind, which queues them to Pinterest boards on a repeating schedule.

When a pin click converts to a sale, Etsy sends the order to Printful through their API integration. Printful prints the garment, ships it, and sends tracking back to the shop. My only manual tasks are reviewing new designs and answering occasional customer messages.

## Numbers that shape the process

I batch twenty quote designs per production cycle. A typical t-shirt lists at $24.99. After the base cost and platform fees, I keep roughly $7 to $9 per sale. Pinterest pins have a long lifespan; a single well-designed quote pin can drive clicks for months after it is first published.

## The honest limitation

Automation removes the fulfillment work, but it does not remove the need for design testing. Some quote niches convert well and others sit idle, so I still spend time reviewing which phrases actually sell before I scale them.

## What I would do first

If I were starting over, I would open a free print-on-demand account, upload five quote designs using a bold sans-serif font, create five matching Pinterest pins at 1000 by 1500 pixels, and connect the shop to a scheduler. The rest is repetition and measurement.
