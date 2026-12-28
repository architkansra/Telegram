# AI agents tee design

# How I Use AI Agents to Design and Sell T-Shirts on Pinterest

I design T-shirts with AI agents, schedule the pins to Pinterest, and route buyers to a print-on-demand store. The system runs without me creating every image by hand, but it still requires a repeatable workflow and honest expectations about margins.

Here is the exact process I use, including the tools, file specifications, and the one trade-off I accept.

## My tool stack

I keep the stack small so the automation does not break when one service changes its pricing.

- **Image generation:** Midjourney for the base artwork. I prompt for flat vector-style graphics, isolated on white, with no text.
- **Background cleanup:** Canva or Adobe Photoshop to remove the background and save a transparent PNG.
- **Print-on-demand:** Printify connected to an Etsy shop. Printful works the same way; I use Printify because the mockup generator handles apparel colors well.
- **Pinterest distribution:** Tailwind for scheduling, though Pinterest’s native scheduler also works.
- **Workflow glue:** Zapier to move new Etsy orders to Printify automatically, though I still verify the first ten orders manually.

## Design specifications I never skip

Pinterest is a visual search engine, so the pin and the product file must meet specific technical standards or they get ignored.

**Tee design file:**
- Format: PNG with transparent background
- Resolution: 300 DPI
- Dimensions: 4500 x 5400 pixels for standard adult sizing
- Color mode: RGB
- Max file size: under 100 MB for most POD upload portals

**Pinterest pin file:**
- Format: JPG or PNG
- Aspect ratio: 2:3 (1000 x 1500 pixels is my default)
- Text overlay: short, high-contrast, readable at mobile thumbnail size
- No more than two fonts per pin

## Step-by-step workflow

1. **Generate the base design.** I run a Midjourney prompt like: `minimalist mountain line art, white background, vector style, flat colors, no text, no shading --ar 4:5 --v 6`. I generate 20 variations per batch and keep the best 5.

2. **Clean and vectorize.** I upload the selected image to Canva, use the background remover, and export as a transparent PNG. If the edges look jagged, I trace it in Illustrator or use a free vectorizer before sizing up to 4500 x 5400 pixels.

3. **Create the product mockup.** I upload the PNG to Printify’s mockup generator, select a unisex cotton tee, and position the design 3 inches below the collar. I save the mockup images that Printify produces.

4. **List on Etsy.** I write a title with the design niche plus “T-shirt,” fill in 13 tags, and set the price so I keep at least $8 to $12 profit after Printify’s base cost and Etsy fees. For a $24.99 tee, my typical take-home is around $9.50.

5. **Build the Pinterest pin.** I take the best mockup, add a simple text overlay in Canva (for example, “Minimalist Mountain Tee”), and export at 1000 x 1500 pixels.

6. **Schedule to Pinterest.** I upload the pin to a relevant board, write a description that includes the design style and apparel type, and set the destination link to the Etsy listing. I schedule 3 pins per design across different boards and different days.

7. **Automate fulfillment.** When
