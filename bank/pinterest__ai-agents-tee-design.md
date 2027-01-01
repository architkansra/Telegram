# AI agents tee design

# AI Agents for T-Shirt Design: My Workflow for Print-on-Demand

I run a small print-on-demand tee shop. For a long time, I drew every graphic myself or hired freelancers to do it. The bottleneck was always the design stage. I now use AI agents—automated workflows that handle concept generation, image creation, upscaling, and mockup assembly—to produce tee designs without sitting in Photoshop for hours.

By "AI agent," I mean a chain of tools working together, not just a single chatbot. In my setup, a language model writes the image prompt, an image generator creates the graphic, an upscaler fixes the resolution, and a mockup tool places the design on a shirt template. The whole chain runs with minimal manual input.

Here is the exact workflow I use.

## Step 1: Pick a narrow niche

I do not design "funny t-shirts." I design for micro-niches such as vintage fishing enthusiasts, indoor plant collectors, or 1990s gym culture. A narrow niche makes it easier to write specific prompts and harder for competitors to copy the exact style.

I keep a running list of niche keywords in a notebook. When I sit down to work, I pick one and ask a language model to generate ten visual concepts based on that niche. For example, if the niche is "retro mountain hiking," the concepts might include a faded sunset ridge, a vintage boot with a trail map inside, or a minimalist campsite logo.

## Step 2: Generate the base image

I paste the chosen concept into an image generator such as Midjourney, DALL-E 3, or Ideogram. I use a prompt formula that includes subject, style, color palette, and composition.

Example prompt structure:

```
A vintage 1970s hiking badge, circular shape, pine tree silhouette, sunset gradient, distressed texture, flat vector style, colors: burnt orange, forest green, cream, white background, no text, high contrast
```

I generate four variations and pick the one with the cleanest lines and the most balanced composition. I avoid images with complex gradients or photorealistic details because they do not print well on cotton.

## Step 3: Remove the background and vectorize

The raw AI image usually comes as a PNG or JPG with a solid background. I run it through a background remover such as remove.bg or Photoshop's select-subject tool. Then I import the clean cutout into Illustrator or Inkscape and trace it to vector.

Vectorizing matters because print-on-demand vendors need scalable files. A raster image that looks fine on a screen can turn pixelated on a large tee. I save the final file as an SVG or a transparent PNG at 300 DPI.

## Step 4: Build the mockup

I place the design on a blank tee template using Canva, Placeit, or the mockup generator inside my print-on-demand platform. I choose one front-center placement and one sleeve placement. I export two mockup images: one for the product page and one for social promotion.

## Step 5: List and price

I upload the design to my print-on-demand provider—such as Printful, Printify, or a similar service—and connect it to my sales channel. I write the title using the niche keyword plus a descriptive phrase, for example: "Retro Mountain Hiking Badge T-Shirt."

Pricing formula I follow: base garment cost plus printing cost plus platform fee, then multiply by 2.5 to 3. If a shirt costs me $12 to produce and ship, I list it between $30 and $36. That leaves room for discounts and ad spend while keeping a workable margin.

## The numbers

In a typical production cycle, I move from niche idea to live listing in about
