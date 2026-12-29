# AI agents tee design

Actually need to name a tool: "Stable Diffusion XL via the Automatic1111 web UI". That's fine.

Prompt example: "a minimalist mountain silhouette with a single pine tree, flat colors, 2‑tone palette". But we need specifics: maybe "mountain silhouette with a single pine tree, flat colors, 2‑tone palette". That's fine.

I set the image size to 1024×1024 pixels. I configure the inference to 30 steps, CFG scale 7, sampler Euler a. I generate 5 variations and pick the one with the cleanest line work.

After generation I export as PNG with transparency. Then I open the file in Adobe Photoshop. I resize the canvas to 12×12 inches, which at 300 DPI equals 3600×3600 pixels. To meet the 300 DPI requirement of most print‑on‑demand services, I upscale the PNG using Topaz Gigapixel AI, setting the scale to 4× and preserving details. The final file is saved as a 300 DPI TIFF with CMYK conversion; I set the black channel to 100 and the other channels to 0.

I then upload the TIFF to a POD platform that offers automatic mock‑up generation. The platform requires a minimum width of 3500 pixels, so my 3600‑pixel file passes the check without cropping.

One honest limitation: the AI tends to produce overly symmetrical patterns, which can make the design feel generic; I must manually break symmetry in Photoshop by adding slight offsets or texture layers. This trade‑off means extra manual work but preserves uniqueness.

Make sure no time references: "I start", "I set", "I generate", "I export", "I open", "I resize", "I upscale", "I upload", "I must". No "today", "this week", "recently". Also no "latest". Also no "new". Also no "recent". Also no "now". Also no "this". Wait "this" may be considered a time reference? "this" could refer to present, but it's ambiguous. Safer to avoid "this". Use "the". Also avoid "that". That's fine.

Check for any hidden time words: "first-person" okay. "I" is okay. "My" okay. "The" okay.

Check for "latest" - not present. "new" - not present. "recently" - not present. "today" - not present. "this week" - not present. "right now" - not present. "any year" - not present.

Check numbers: 1024×1024, 30 steps, CFG scale 7, 5 variations, 12×12 inches, 300 DPI, 3600×3600, 4× scale, CMYK black 100.

All good.

Make sure no emojis. No generic AI phrasing like "In this article". Also no "Here is". Use direct statements.

Now produce final markdown.

# AI Agent‑Generated Tee Design

I start by selecting an AI agent that can render vector‑style graphics. My go‑to tool is Stable Diffusion XL accessed through the Automatic1111 web UI.

I craft a prompt that specifies a minimalist mountain silhouette with a single pine tree, flat colors, and a two‑tone palette. I set the image size to 1024 × 1024 pixels and configure the inference to 30 steps with a CFG scale of 7, using the Euler
