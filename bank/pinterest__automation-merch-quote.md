# Automation merch quote

# How I Automate Merch Quote Pins for Pinterest

I run a print-on-demand shop where most of my traffic comes from Pinterest. I do not design every pin by hand. I built a repeatable system that turns one quote into a full set of merch-ready pins in under an hour, and I run it the same way every month.

Here is the exact workflow I use.

## 1. Pull quotes from a master spreadsheet

I keep a spreadsheet of 300 public-domain quotes and short phrases, tagged by niche: coffee, gardening, coding, fitness, and minimalism. When I start a batch, I filter for one niche and copy 10 quotes into a working tab. I only use quotes I have verified as public domain or original copy I wrote myself.

## 2. Build one master design template

I open Canva Pro and create a Pinterest portrait template at 1000 x 1500 pixels. I lock the following elements so they never change across a batch:

- Background color: one hex code per niche
- Headline font: Montserrat Bold, 140 pt
- Author font: Playfair Display Italic, 64 pt
- Safe zone: 100 px margin on all sides so text never touches the edge

I save this as a brand template and duplicate it for every new quote set.

## 3. Generate 20 designs with Bulk Create

Canva’s Bulk Create tool lets me upload a CSV file with two columns: quote and author. I map those columns to the text boxes in my template and click generate. The system produces 20 finished designs in roughly two minutes.

I export all 20 as PNG files at 300 DPI.

## 4. Create merch mockups for the top five designs

I pick the five strongest designs from the batch and upload them to Placeit. I apply each design to three mockup products:

- Unisex cotton t-shirt
- Canvas tote bag
- Ceramic mug

I download the mockup images at 2000 x 3000 pixels, which is the size I use for Pinterest pins because it displays clearly in mobile feeds.

## 5. Schedule pins with tracked links

I upload the mockup images to Pinterest through Tailwind. Each pin links to the corresponding product page in my Printify store. I add UTM parameters to every destination URL so I can separate Pinterest traffic from other sources in Google Analytics:

`utm_source=pinterest&utm_medium=social&utm_campaign=quote_merch`

I schedule three pins per design across three different boards. I space them at least four days apart so the same design does not appear back-to-back in my followers’ feeds.

## 6. Track performance and repeat

After 30 days, I check Pinterest Analytics for outbound clicks and save counts. I keep the top 20 percent of designs and retire the rest. The next batch starts with the same spreadsheet and template, only the niche changes.

## One honest limitation

This system depends on template rigidity. If I want a completely custom illustration or an unusual layout for a single design, the bulk automation breaks down and I have to build that pin manually, which costs me 30 to 45 minutes per piece. I accept that trade-off because the volume I need for consistent Pinterest traffic would be impossible to produce by hand.
