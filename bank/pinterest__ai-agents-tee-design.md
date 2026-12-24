# AI agents tee design

# Designing T-Shirts With AI Agents: My Repeatable Workflow

I design t-shirt graphics for a small print-on-demand shop, and over the past year I moved from manual Illustrator sessions to a pipeline where AI agents do roughly 70% of the heavy lifting. The shirts still look intentional, not auto-generated, because I treat the agents as junior designers with strict art-direction rules. Here is the exact workflow I run, including the parts that broke before I fixed them.

## What I Mean by "AI Agent" Here

Not a chatbot you prompt once. I use agent-style tools that take a goal, break it into steps, and iterate: an image-generation agent for concepts, a vectorization agent for production files, and a QA agent that checks contrast, safe zones, and readability. The agents pass files between each other through a shared folder; I only intervene at decision gates.

## The 5-Step Pipeline

**1. Brief the concept agent (5 minutes).**
I write a one-paragraph brief with four locked fields: subject, mood, palette (max 3 hex colors), and print method. Example: "Retro-futurist robot bartender holding a shaker, muted teal and cream, screen print, 4-color max." I keep a swipe file of 40 reference images in a folder named `style-refs/` and point the agent at 3 of them. The agent generates 12 variations in about 90 seconds.

**2. Cull to 3.**
I delete anything with text artifacts, off-palette colors, or faces that drift into uncanny territory. Usually 8 of 12 go. I have a rule: if I cannot tell within 2 seconds what the image is, it is gone.

**3. Vectorize and clean (10 minutes).**
The vectorization agent converts the raster to SVG at 300 DPI equivalent. I then run a manual pass in Affinity Designer: merge overlapping paths, reduce node count (I aim under 5,000 nodes per design to keep print files light), and outline any text. Agents leave messy compound paths; skipping this step caused a $340 reprint last quarter.

**4. QA gate.**
The QA agent checks: 0.25" safe zone from trim, minimum 1pt line weight at print size, contrast ratio against the shirt color, and a simulated 2-pass screen print. I reject roughly 40% of designs at this gate. Most failures are line weights too thin to hold ink.

**5. Mockup and tag.**
The agent drops the design onto 5 shirt mockups (front, back, sleeve, fold, ghost) and writes a metadata file: title, tags, alt text. I review tags manually because agents overstuff them.

## Numbers That Matter to Me

- Concept-to-final ratio: 12 generated, 3 kept, 1 printed. That is normal; do not fight it.
- Time per design: ~25 minutes of my time, down from ~90 before agents.
- Cost: $0.18 per design in API usage, versus $45 when I outsourced vector work.
- Reprint rate dropped from ~12% to under 2% after I added the QA gate.

## The Trade-Off I Live With

Speed costs distinctiveness. Because the concept agent trains on broad style references, my early designs all looked like they came from the same shop. The fix was not better prompting; it was restricting the reference set to my own 40-image style library and refusing to use trending style tags. Designs are now recognizable as mine, but I generate fewer winners per session. That is the honest exchange: agent speed versus a recognizable voice.

## One Limitation to State Plainly

Agents cannot judge printability the way a human separator does. They will happily output gradients that look gorgeous on screen and fall apart on a 6-color press. I keep a physical swatch book on my desk and check every gradient against it. If you skip that step, you will eat reprints.

## What I Would Tell a Beginner

Lock your palette before you generate anything. Unconstrained color is where agent output stops looking designed and starts looking like a slot machine. Three colors, named hex codes, stated in the brief. Everything else follows from that.
