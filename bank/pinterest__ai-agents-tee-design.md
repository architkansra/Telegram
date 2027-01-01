# AI agents tee design

# How I Design T-Shirts with AI Agents

I run a print-on-demand t-shirt shop, and I do not sketch every design by hand. My workflow uses AI agents to generate the base artwork, then I prepare the files for production. The entire process runs on a repeatable system rather than one-off inspiration.

## The Tools I Use

- **Midjourney** for image generation  
- **Upscayl** for upscaling to print resolution  
- **Adobe Illustrator** (or Inkscape as a free alternative) for vector cleanup  
- **Remove.bg** for background stripping  
- **Printful** or **Printify** for fulfillment and mockups  

## Step-by-Step Workflow

**1. Prompt for tee-specific composition**  
I write prompts that account for garment printing, not just digital art. A standard prompt looks like:  
`t-shirt design, flat vector illustration, centered subject, white background, bold outlines, minimal color palette, no text, no shadows, --ar 4:5 --stylize 250`

The `--ar 4:5` ratio keeps the design tall enough for a front chest or full print without excessive cropping later.

**2. Generate and select**  
I run the prompt and generate four variations. I look for clean edges and a subject that fits inside a 12-inch by 16-inch print area. If the AI adds extra fingers, weird geometry, or text gibberish, I discard it and re-roll.

**3. Upscale to production resolution**  
Print-on-demand vendors require high resolution. I upscale the selected image to at least 4500 by 5400 pixels at 300 DPI. Upscayl handles this in batch, and I save the output as a PNG.

**4. Remove the background**  
Even with a white background prompt, AI images often have subtle gradients or compression artifacts. I run the file through Remove.bg, then check the edges at 200 percent zoom. Any halo around the subject gets erased manually in Illustrator.

**5. Vector trace or color separate**  
For screen printing, I trace the raster image in Illustrator to create clean vector paths. For direct-to-garment printing, I keep the high-resolution PNG but convert the color profile to sRGB and flatten transparency.

**6. Build the mockup**  
I place the finished design on a blank tee template. I position the graphic 3 inches below the collar for a standard adult unisex shirt. I export two images: one flat lay for the product page and one lifestyle mockup for Pinterest.

**7. List and syndicate**  
I upload the design to my POD platform, set the price, and push the listing to my shop. I then create a vertical Pinterest pin at 1000 by 1500 pixels using the lifestyle mockup and a short headline about the design niche.

## One Honest Limitation

AI agents struggle with legible text inside a design. If my niche requires a slogan or typography, I generate the graphic with AI and add the lettering myself in Illustrator. Relying entirely on AI for text-heavy tees produces misspelled or unreadable results, so I treat the agent as an illustrator, not a graphic designer.

This system lets me publish new designs on a schedule instead of waiting for creative blocks to clear. The upfront setup takes time, but once the prompt templates and print specs are locked in, each design moves from idea to listing in under an hour.
