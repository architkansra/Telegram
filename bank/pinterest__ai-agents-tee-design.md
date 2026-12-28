# AI agents tee design

I started using automated workflows for tee design because repeat clients and seasonal campaigns were eating up hours that could be better spent on strategy and client communication. The goal wasn't to replace creative decision-making, but to eliminate the grunt work that kept me from scaling.

### A Repeatable Workflow in Four Steps

1. **Concept generation with structured prompts**  
   I feed a short, consistent prompt structure into a generative tool, focusing on composition, style cues, and garment type. The prompt always includes placeholders for color palette, motif, and target aesthetic, which lets me swap variables without rethinking the whole prompt from scratch.

2. **Vector cleanup and separation prep**  
   Raw AI output rarely comes export-ready for screen printing or DTG. I use a vector-tracing step—either through a dedicated app or a manual path-tool pass—to convert the raster concept into clean lines. This step is where the most time is saved compared to starting from a blank canvas.

3. **Color palette and garment simulation**  
   I apply a fixed palette of inks or DTG-compatible colors, then preview the design on a few base shirt colors. This avoids the "surprise factor" when the design hits production and lets me lock in colors before the client sign-off.

4. **Batch export and folder organization**  
   Once a design passes cleanup, I export three file types (vector AI/EPS, high-res PNG with transparent background, and a mockup JPEG for preview) into a single client/collection folder. A simple naming convention—`[client]-[design#]-[variant].filetype`—keeps everything searchable months later.

### Concrete Numbers from My Workflow

- **Design cycle:** Going from a brief to a production-ready set of 8–12 variants now averages under 4 hours, compared to roughly 3 full days when I was hand-drawing every concept.
- **Revision turnaround:** Clients typically receive their first full mockup set within 24 hours of signing off on the brief, because the heavy lifting (concept generation + initial cleanup) is already done.
- **Variant volume:** One active prompt structure can reliably produce 10+ visually distinct designs in a single session, each with different motif arrangements or color treatments.

### One Honest Limitation

The automation is only as good as the prompt structure and the cleanup step. I’ve found that AI-generated line art, especially for intricate illustrative styles, often requires manual refinement to achieve clean separations for screen printing. If I skip the vector-tracing pass, the final output ends up needing more cleanup than if I’d just started with a sketch. The trade-off is that the upfront prompt-engineering and cleanup time is front-loaded, but it pays off across multiple projects and clients.

### Why This Stays Useful Months (or Years) From Now

The workflow doesn’t rely on any single model’s capabilities or a specific platform’s featureset. It’s built on repeatable processes—prompt structure, vector preparation, color mapping, and file organization—that remain valid regardless of which generative tool is current. That’s the whole point of writing it as a backup: it should read just as clearly six months from now as it does today.
