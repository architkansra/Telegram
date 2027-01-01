# AI agents tee design

# AI-Assisted Tee Design: A Practitioner's Workflow

I started putting AI agents to work on tee designs about three years ago, looking for a way to scale custom apparel without sacrificing visual quality. What began as an experiment with text-to-image generation has become a repeatable workflow I use for print-on-demand batches, niche hobby markets, and personal projects. Here’s how it works, the numbers behind it, and the one honest trade-off I’ve learned to live with.

### The workflow I use

1. **Prompt generation** – I keep a running list of concept prompts organized by theme, audience, and color palette. Each prompt follows a simple structure: subject, style modifier, composition note, and color constraint. Example: “minimalist mountain silhouette, vector art style, limited to two ink colors, centered composition.”

2. **Image generation** – I run each prompt through a text-to-image agent that outputs a grid of four variations. I don’t cherry-pick blindly; I evaluate each grid for line clarity, color separation, and scalability. Typically, one or two images in each grid have clean enough edges for vector conversion.

3. **Vector conversion** – The raw output gets fed into a vector-tracing utility. I adjust the tracing threshold to preserve detail without over-simplifying. The goal is a clean SVG or PDF that can be resized from a baby onesie to a tall-t-shirt without quality loss.

4. **Color separation and file prep** – I separate the vector art into distinct color layers, typically keeping the palette to two or three ink colors to reduce production costs. I export each layer as a separate file and add bleeds and registration marks according to the print-on-demand platform’s spec sheet.

5. **Mockup and upload** – I drop the final files into a mockup generator, check placement on three shirt styles (crew neck, v-neck, long-sleeve), and upload the listing. The whole loop—from prompt to live listing—takes me about twelve to fifteen minutes per design, depending on concept complexity.

### Numbers I’ve seen

- **Variation quality**: About 30% of generated grids contain at least one image ready for vector tracing without major cleanup.
- **Time per design**: Roughly 12–15 minutes from prompt to uploaded listing, compared to 45–90 minutes using traditional sketch-to-vector methods.
- **Rejection rate**: Roughly 1 in 5 designs gets flagged by the print-on-demand platform for resolution or color-profile issues, usually because the original generation had too many subtle gradients for reliable separation.

### The honest limitation

The biggest trade-off I’ve encountered is control over fine detail. AI agents are excellent at generating compositions and styles within their training distribution, but they struggle with specific technical requirements—exact line weights, custom typography kerning, or complex multi-color separations that a human artist would handle with intentional adjustments. When a design hits that wall, I either modify the prompt to stay within the agent’s strengths or revert to manual illustration for that particular piece. It’s a matter of knowing which parts of the process the agent accelerates and which parts still need a human eye.
