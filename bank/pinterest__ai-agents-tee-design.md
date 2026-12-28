# AI agents tee design

# Building a T-Shirt Design System With AI Agents

I run a print-on-demand tee shop that feeds almost entirely from Pinterest traffic. I do not hire designers, and I do not keep inventory. Instead, I use AI agents to generate the artwork, format the listings, and schedule the pins. The system runs on a repeatable loop rather than one-off inspiration.

Here is how I build it, with the exact tools and numbers I use.

## Step 1: Search for design angles before generating anything

I open Pinterest and type broad phrases into the search bar, such as "minimalist hiking tee" or "vintage cat graphic shirt." I look at the autocomplete suggestions and save the pins that have high save counts. I write down three to five keyword phrases that appear repeatedly. This tells me what buyers are already saving, so I am not guessing at demand.

I keep a spreadsheet with columns for keyword, niche, and target audience. I aim for 20 to 30 keyword rows per batch before I open any design tool.

## Step 2: Generate the base artwork with AI agents

I use Midjourney for the initial image generation. My standard prompt structure is:

```
/imagine prompt: [subject], [style], flat vector, white background, no text, no watermark, --ar 4:5 --v 6
```

Example: `retro camping tent, sunset gradient, flat vector, white background, no text, no watermark, --ar 4:5 --v 6`

I generate four variations per prompt and select the one with the cleanest lines. I upscale the chosen image using the tool’s built-in upscaler, then export it at maximum resolution.

For text-heavy designs, I switch to Ideogram because it renders typography more reliably than image-only models.

## Step 3: Convert to production-ready files

A tee printer needs a vector or a high-resolution transparent PNG, not a compressed web image. I run the upscaled AI output through Vectorizer AI to convert it to SVG. If the lines are too complex, I open the file in Adobe Illustrator and simplify the paths manually.

I set the artboard to 4500 by 5400 pixels at 300 DPI. This is the standard sweet spot for direct-to-garment printing across most print-on-demand platforms. I export a transparent PNG and an SVG file for each design.

## Step 4: Build mockups and Pinterest pins

I place the design on a blank tee mockup using Canva or Smartmockups. I use a neutral background so the shirt stands out in a feed.

For the Pinterest pin, I create a 1000 by 1500 pixel vertical image. I place the mockup on the left two-thirds and a short text overlay on the right third. The text uses a bold sans-serif font and stays under six words. I export the pin as a PNG at 2x resolution so it stays crisp on mobile screens.

## Step 5: Connect to print-on-demand and schedule

I upload the design files to Printful and link it to my store. I set the retail price so that after base cost and platform fees, I keep between $8 and $12 per shirt.

Once the product is live, I create a pin in Tailwind pointing directly to the product page. I schedule the pin to publish during high-traffic windows and add it to three relevant boards. I repeat this process for every new design.

I batch this workflow: one session generates ten designs, ten mockups, ten pins, and ten scheduled posts. That keeps the shop stocked without daily manual work.

## The limitation

AI agents handle image generation and layout quickly, but they do not check for trademarks or copyright conflicts. I still have to manually search
