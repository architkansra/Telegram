# Automation merch quote

# How I Automate Merch Quote Pins for Pinterest

I run a print-on-demand shop that earns most of its traffic from Pinterest, and I stopped designing quote pins by hand after I hit a wall at two hundred designs. Making each pin individually meant choosing fonts, resizing images, typing copy, and uploading one file at a time. It was not sustainable, so I built an automation system that turns a spreadsheet of quotes into a queue of Pinterest-ready designs.

Here is the exact setup I use.

## The spreadsheet

I keep a Google Sheet with five columns: quote text, attribution, category, product link, and pin status. Each row is one potential pin. I aim for quotes under sixty characters so they stay readable on mobile screens. Short copy wins on Pinterest because most users scroll fast.

## The design template

I build one master template in Canva at 1000 by 1500 pixels, which is the standard 2:3 Pinterest aspect ratio. I lock the background layer, set two font pairings—one bold sans-serif for the quote and one serif for the attribution—and leave two text boxes marked as merge fields. The template also includes a small placeholder for a product image or brand mark in the bottom corner.

## The automation connection

I connect the Google Sheet to the design output using Make.com (Zapier works as an alternative). The scenario watches for new rows marked "ready," pulls the quote and attribution into the Canva template, generates a unique PNG for each row, and drops the finished file into a designated Google Drive folder. I run the scenario once a week and usually process between fifty and one hundred pins in a single batch.

## Uploading to Pinterest

Once the images are in Drive, I upload them to a Pinterest Business account. I use the product link from the sheet as the destination URL, write a description that includes the category and a plain-language call to action, and assign each pin to a relevant board. I schedule pins to publish across several days rather than dumping them all at once, which keeps the board active without looking like a spam burst.

## One honest limitation

The trade-off is visual repetition. Because every pin uses the same locked template, a viewer who sees ten pins from my board in one session will notice they all look alike. I mitigate this by rotating background colors and swapping the accent font every few months, but automation will never match the uniqueness of fully custom illustration.

If you are selling merch through Pinterest, this system removes the manual design bottleneck so you can focus on the quotes and the products instead of resizing images by hand.
