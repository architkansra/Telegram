# AI agents tee design

# AI Agent Tee Design

I design t-shirts using a chain of AI agents instead of drawing every graphic by hand. My setup runs three agent steps per design: one for niche research, one for image generation, and one for print-ready cleanup. I typically produce twenty variations in a single batch before selecting three to upload.

The first agent scrapes best-selling tee categories and returns keyword clusters. I feed those into Midjourney with aspect ratio `--ar 4:5` and stylize set to 250. For text-heavy designs, I switch to Ideogram because it renders letters more reliably. I upscale every selected image to 4500 by 5400 pixels at 300 DPI, which is the baseline most print-on-demand vendors require.

The cleanup agent runs the image through Remove.bg to strip the background, then I open the result in Photoshop to check edge halos. I limit the palette to six colors or fewer to keep DTG printing costs predictable. If the design includes text, I manually verify spelling; AI agents still drop letters or invent words on about one in four outputs.

For mockups, I use Canva Smartmockups to place the design on five garment colors. I save the mockups as PNGs under two megabytes each so Pinterest pins load quickly. The listing agent drafts titles and tags using the same keyword cluster from step one, then I push the files to Printful and connect them to my shop.

One honest limitation: AI agents are excellent at generating volume, but they are inconsistent with brand coherence. I spend roughly ten minutes per design unifying line weight and simplifying the color separation before the file goes to production. Without that manual pass, the shirts look like a random collection rather than a cohesive line.

If you are building an automated online-earning system around tee design, start with one agent chain and lock the output dimensions before you scale. The system only earns if the print files are production-ready.
