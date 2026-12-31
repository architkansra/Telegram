# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell on Pinterest

I run a small print-on-demand shop where every tee starts as an AI-generated concept. My workflow uses three linked agents: one writes image prompts, one critiques them for print-readiness, and one formats the final assets for Pinterest and product listings. I do not rely on a single magic prompt. I use a system.

Here is how I build it, step by step.

## Step 1: Generate the base art with image AI

I start in Midjourney with aspect ratio `--ar 4:5` and stylize `--s 250` for clean vector-style illustrations. I keep the subject centered and leave at least 20 percent empty space around the edges so the design does not get crushed by seams or hems.

When a design needs legible text—like a short phrase or a date—I switch to Ideogram because it handles typography better than most image models. I generate the text layer separately, then composite it in Photoshop.

Typical specs I export:
*   4500 x 5400 pixels
*   300 DPI
*   PNG with transparent background
*   sRGB color profile

## Step 2: Clean up with a second agent and manual fixes

Before anything goes to print, I run the image through an upscaler (I use Topaz Gigapixel at 2x) and then a background remover. I inspect the output at 100 percent zoom. AI often adds stray pixels, weird halos, or soft edges that look fine on screen but look cheap on fabric.

I spend about ten minutes per design in Photoshop fixing:
*   Jagged edges around text
*   Muddy color transitions
*   Elements that bleed too close to the canvas border

## Step 3: Build Pinterest pins from the tee art

Pinterest rewards vertical imagery, so I do not pin a flat product photo. I build a 1000 x 1500 px pin in Canva. The layout is:

*   Top 40 percent: lifestyle mockup of the tee on a model
*   Middle 40 percent: the isolated design on a solid background
*   Bottom 20 percent: short title and my shop name

I create three color variations of every design (cream, black, and navy usually) and make one pin per variation. That gives me multiple pins from a single concept without generating new art.

## Step 4: Publish and sync

I upload the final PNG to Printful, set it on a unisex cotton tee, and push it to my Shopify store. I copy the product URL into the Pinterest pin description, add three to five keyword phrases (for example, "minimalist line art tee," "graphic t shirt gift," "black cotton tee"), and schedule the pin.

I batch this work. One morning of prompt generation yields five to seven finished designs, which become fifteen to twenty pins over the following weeks.

## The honest limitation

AI agents excel at producing variety, but they are terrible at consistency. If I run the same prompt twice, I get two different art styles. That means my shop can end up looking like a gallery instead of a brand. I have to manually curate and often redraw elements by hand to keep a cohesive visual identity across my tee collection. The agents do the volume; I do the editing.
