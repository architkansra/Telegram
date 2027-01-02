# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Print-on-Demand

I sell tee designs through print-on-demand shops, and I use AI agents to handle the production pipeline from concept to upload-ready file. Instead of drawing every graphic by hand, I set up a small agent team that generates concepts, refines prompts, cleans up backgrounds, and formats files for apparel printers. Here is the exact workflow I run, including the tools, file specs, and numbers I track.

## The Agent Stack

I run the workflow through Make.com connected to the OpenAI API. The setup uses three agents in sequence:

* **Agent 1 (Concept generator):** Takes a niche keyword—such as "vintage hiking" or "minimalist astronomy"—and outputs 12 design prompts. I keep a running list of 200 evergreen niches in a Google Sheet, and the agent pulls from that list on a schedule.
* **Agent 2 (Image generator):** Sends the prompts to Midjourney via API. I request four variations per prompt at 1024 x 1024 pixels, then upscale the strongest candidates to 4500 x 5400 pixels at 300 DPI, which is the standard print size for most direct-to-garment printers.
* **Agent 3 (Prep agent):** Sends the selected images to Remove.bg for background stripping, then to a Photoshop action via API that converts the file to sRGB PNG with a transparent background. The agent names each file using the niche and design number so I can batch-upload them later.

I generate roughly 60 finished tee designs per week across three shops. Each design costs about $0.06 in API and processing fees.

## Pinterest Pin Setup

Because I also drive traffic with Pinterest, I create a design pin for every tee listing. I use a 2:3 aspect ratio (1000 x 1500 pixels), place the mockup on the left third of the pin, and add a short text overlay on the right using Canva’s brand kit. I save the pin as a PNG under 2 MB and upload it to Tailwind with three evergreen keywords pulled from the same niche sheet I use for design concepts.

I link each pin directly to the product page, not to a blog post. I have found that pins with a clear product shot and a single line of text—such as "Camping Tee, Unisex Fit"—convert better than lifestyle collages.

## One Limitation

AI image generators still struggle with legible text on apparel. If a design includes a slogan or typography, I usually have to rebuild the text layer manually in Canva or Illustrator after the agent exports the graphic. I do not rely on agents for text-heavy designs unless I am prepared to fix the lettering by hand.

## What I Track

I keep a simple spreadsheet with these columns: niche, design ID, agent prompt, Pinterest pin URL, product listing URL, and monthly units sold. I review it monthly and pause any design that has not sold after 90 days. The agents keep generating new concepts while I prune the underperformers.

This system removes the manual bottleneck of designing one tee at a time, but it still requires a human to approve the final file before it goes to print.
