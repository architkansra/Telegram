# AI agents tee design

# AI Agents for T-Shirt Design: My End-to-End Workflow

I build automated t-shirt businesses using AI agents rather than drawing every graphic myself. The system I run handles niche research, image generation, mockup creation, and listing uploads with minimal daily oversight. Here is the exact process I use, including the tools, file specifications, and the one trade-off you need to accept before starting.

## What an AI Agent Does in My Tee Design Workflow

I do not treat an AI agent as a single chatbot that spits out a finished shirt. I use a small stack of connected tools where one agent handles research, another generates the artwork, and a third formats the files for print-on-demand (POD) platforms.

My agent stack looks like this:

- **Niche research agent:** Scrapes best-selling shirt categories and identifies underserved sub-niches using keyword volume and competition data.
- **Image generation agent:** Runs prompts through Midjourney or Ideogram to create vector-style graphics optimized for apparel.
- **Preparation agent:** Removes backgrounds, upscales to print resolution, and organizes files by collection.

I review the output manually before anything goes live, but the agent does 80 percent of the production work.

## Tools and Specific Settings I Use

| Step | Tool | Setting / Specification |
|------|------|-------------------------|
| Graphic generation | Midjourney or Ideogram | `--ar 4:5` for vertical shirt designs, `--stylize 250` for clean line art |
| Vector tracing | Adobe Illustrator or Inkscape | Image Trace with 6-color limit for screen-print friendly files |
| Background removal | Remove.bg or Photoshop | Export as transparent PNG at 300 DPI |
| Mockups | Placeit or Canva | 1000 x 1500 px for Pinterest pins; 2000 x 2000 px for store listings |
| Print-on-demand | Printify or Printful | DTG (direct-to-garment) for full color; screen print for designs under 8 colors |
| Listing platform | Etsy or Shopify | $24–$32 retail price, targeting $12–$18 profit after base cost and fees |

I keep my master design files at **4500 x 5400 pixels at 300 DPI**. This is the safest resolution for most DTG printers and prevents pixelation on large shirt sizes. For screen-print submissions, I reduce the palette to **six solid colors** and provide separate color-separated files.

## My Step-by-Step Production Process

**Step 1: Define the niche.**  
I give my research agent a seed keyword like "fishing dad gifts" or "minimalist plant mom." The agent returns 20–30 micro-niches with estimated monthly search volume and existing competition counts. I pick niches with under 5,000 competing listings and clear visual identities.

**Step 2: Generate the graphic.**  
I run a prompt through my image agent. Example structure:

> "Minimalist t-shirt graphic, [subject], flat vector art, white background, thick clean outlines, limited color palette, no text, no shading, suitable for apparel print --ar 4:5 --v 6"

I generate 4–6 variations per concept and select the one with the cleanest lines and most balanced negative space.

**Step 3: Clean and vectorize.**  
I remove the background in Remove.bg, then trace the image in Illustrator. I check that all strokes are at least **1.5 points thick** so they do not disappear when printed on heathered fabric. I save the final file as both a transparent PNG and an SVG
