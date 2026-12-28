# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Pinterest-Driven Print-on-Demand

I start every design session with a spreadsheet of keywords, not a blank canvas. My system pulls search terms from Pinterest’s autocomplete, checks them against low-competition niches, and feeds them into an image-generation agent. The agent returns concept art, text layouts, and mockup-ready files in about fifteen minutes. From there, I do the final quality check and push the design to a print-on-demand supplier.

Here is the exact workflow I run.

## Step 1: Keyword and niche filtering

I keep a running list of evergreen tee niches—dog breeds, hobby-specific phrases, minimal geometric statements, and local pride designs. Before anything gets generated, I verify search volume on Pinterest by typing a seed phrase into the search bar and noting the suggested completions. I only move forward with terms that show a clear visual pattern in existing pins but have fewer than a few thousand direct results for that exact phrase.

## Step 2: AI image generation

I use Midjourney for the base artwork and Ideogram when the design needs legible typography. A typical prompt structure looks like this:

`minimalist t-shirt graphic, [niche keyword], flat vector, white background, no shading, bold outlines, --ar 4:5 --v 6 --stylize 250`

I generate four variations per keyword. If the design requires words—like “Weekend Vibes” or a breed name—I run the same concept through Ideogram because it handles text rendering more reliably than most image models. I save the best result at 1024 x 1024 pixels minimum.

## Step 3: Cleanup and file prep

Raw AI output is rarely print-ready. I import the selected image into Canva on a 4500 x 5400 pixel artboard at 300 DPI. That dimension covers most print-on-demand suppliers’ maximum print area. I remove the background using Remove.bg, then refine edges manually if the AI left halos around fine lines. I export the final artwork as a transparent PNG.

If the design includes text, I set the typography inside Canva rather than relying on the image generator. This lets me adjust kerning and swap fonts without regenerating the whole graphic.

## Step 4: Mockup generation

Before uploading to a supplier, I create a lifestyle mockup. I use Canva’s Smartmockups or Placeit to drop the transparent PNG onto a blank tee. I choose a neutral garment color that contrasts with the ink—usually heather gray, navy, or white—and save the mockup as a 1000 x 1500 pixel JPEG. That 2:3 aspect ratio matches Pinterest’s preferred pin dimensions.

## Step 5: Pin assembly

I build the actual Pinterest pin in Canva using the same 1000 x 1500 pixel canvas. The mockup fills most of the frame. I add a short headline in a bold sans-serif font, keep the word count under ten words, and include my shop URL in the pin description, not on the image itself. I save two versions: one with a white border for feed visibility, and one borderless for board aesthetics.

## Step 6: Upload and automation

I connect my print-on-demand account—Printful or Printify, depending on the garment catalog—to my shop platform. Once the design is live, I schedule the pin through Tailwind or Pin Generator. I set it to publish to a niche-specific board and cross-post to a broader “tee designs” board. The pin links directly to the product page, so a click can convert to an order without me touching the transaction.

## Honest limitation

The biggest trade-off is consistency at
