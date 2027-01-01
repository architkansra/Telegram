# AI agents tee design

# My AI Agent Workflow for T-Shirt Design

I started using AI agents for t-shirt design after I realized I was spending more time removing backgrounds and resizing mockups than actually creating. In my setup, an AI agent is a chained sequence of tools that takes a niche idea and outputs a print-ready graphic plus a Pinterest-ready pin image without me touching every step by hand.

## The tool stack I use

- **Ideogram** for designs that include text or slogans
- **Midjourney** for illustration-heavy graphics
- **Remove.bg** for background isolation
- **Canva** for mockup placement and pin layout
- **Printful** or **Printify** for print-on-demand fulfillment
- **Make** to watch a folder and move finished files between tools

I work at 4500 x 5400 pixels at 300 DPI for the main design file. That size covers most print-on-demand vendors and leaves room for cropping into different pin ratios later.

## My design-to-pin workflow

**Step 1: Generate the core graphic**  
I write a prompt that specifies the art style, color palette, and shirt color. For example, instead of asking for "a cool cat shirt," I prompt for "flat vector illustration of a sleeping tabby cat, minimalist line art, navy blue background, no text, white outline, centered composition." I generate four variations and pick the one with the cleanest lines.

**Step 2: Clean and isolate**  
I run the selected image through Remove.bg to strip the background, then check the edges in Canva. If the AI left halo artifacts around fur or hair, I use the erase tool to fix them manually. A clean cutout matters more than a perfect generation because print providers reject files with messy transparency.

**Step 3: Build the mockup**  
I place the cutout on a blank t-shirt template in Canva. I position the design 3 to 4 inches below the neckline for adult unisex tees. I save the mockup as a PNG at 2000 x 2000 pixels.

**Step 4: Create the Pinterest pin**  
Pinterest performs best with vertical images, so I use a 1000 x 1500 pixel canvas. I drop the t-shirt mockup on the left third of the pin and add a short headline on the right third using a bold sans-serif font. I keep the headline under six words and use high contrast against the background. I export the pin as a JPG at 80% quality.

**Step 5: Automate the hand-off**  
I have Make monitor my design folder. When a new pin file appears, it copies the image and the product title to my Pinterest scheduler and to my store’s draft listing. I still review the draft before publishing, but the file movement happens without me.

## One honest limitation

AI agents handle execution well, but they do not check for trademarks or copyrighted phrases. I once generated a shirt with a popular sports slogan that looked great but could not be sold legally. I now run every text-based design through a trademark search tool before I upload it, which adds an extra step but prevents account strikes.

If you are building this for the first time, start with one niche and ten designs. Measure which pins get saves and clicks, then double down on the visual style that performs. The system scales only after you know what your audience actually wants to wear.
