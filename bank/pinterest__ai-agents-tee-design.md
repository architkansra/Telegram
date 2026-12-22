# AI agents tee design

# AI Agent T-Shirt Design: My Workflow for Print-on-Demand Merch

I've been running a small print-on-demand merch shop for about three years, and last year I started routing my design work through AI agents instead of doing every mockup by hand. The results aren't perfect, but my weekly design output went from maybe four shirts to sixteen, and my return rate on print quality actually dropped. Here's the exact workflow I use, the tools I lean on, and where the whole thing still breaks.

## The Setup I Actually Use

My stack is deliberately boring and cheap. I run a single agent pipeline built on a local ComfyUI instance for image generation, a small Python script for batch prompting, and a free-tier account on Printful for mockups and fulfillment. Total monthly cost: about $12 for the GPU cloud instance I rent by the hour, plus the occasional Printful sample order. I don't use Midjourney's web UI for bulk work because the subscription model fights my workflow — I need API-style batch control, not chat prompts one at a time.

The agent itself isn't fancy. It's a thin orchestration layer that takes a one-line concept ("retro mountain biker with 90s neon palette"), expands it into six structured prompts with consistent style tokens, generates images at 4000x4000 pixels, runs a background-removal pass, and drops the final PNGs into a dated folder. The whole run takes roughly eight minutes per concept batch.

## The Prompt Template That Actually Works

Early on I wasted weeks with vague prompts and got muddy, unsellable results. The breakthrough was forcing structure. Every prompt I send now follows this exact template:

```
[SUBJECT], [STYLE], [PALETTE], [COMPOSITION], t-shirt design,
isolated on white background, vector-friendly, bold lines,
no gradients, print-ready, 4000x4000
```

A real example that sold forty-seven units in its first month:

```
retro mountain biker mid-air jump, 80s BMX poster style,
neon cyan and hot pink on black, centered composition,
t-shirt design, isolated on white background, vector-friendly,
bold lines, no gradients, print-ready, 4000x4000
```

The "no gradients" and "vector-friendly" tokens are the secret sauce. Print-on-demand works poorly with soft gradients and photographic detail. Flat, bold, high-contrast designs survive the screen-printing and DTG processes far better, and my reprint rate dropped from roughly 12% to under 3% once I enforced that constraint.

## Quality Control: The Step I Refuse to Skip

The agent generates; I still approve. Every batch goes through a fifteen-minute manual review where I check three things:

1. **Edge clarity** — zoom to 200% and look for halos or frayed edges around the subject. The background-removal pass sometimes leaves a faint gray fringe that looks terrible on a dark shirt.
2. **Text legibility** — if the design includes any lettering, I read it at thumbnail size. If I can't read it at 40 pixels wide, customers won't either.
3. **Printability** — I check the color count. Anything over six distinct colors gets rejected or simplified, because multi-color screen printing kills my margins and DTG on some fabrics washes out.

I reject roughly one in four generated designs. That's normal and healthy. The agent is a draft machine, not a decision maker.

## Mockups and Listing

For mockups, I use Printful's built-in generator rather than paying for a separate mockup subscription. I keep a library of twelve base mockups — five male models, four female, three flat lays — and rotate them so my shop doesn't look like a template factory. Each design gets three mockup variants minimum: front view, lifestyle shot, and a flat lay on a neutral background.

Listing copy is also agent-assisted but human-edited. I feed the approved design title and a one-sentence description into a text agent, get back a SEO-optimized listing blurb, then rewrite the first two lines myself because the agent tends to open with clichés I find embarrassing.

## The Honest Limitation

Here's where I have to be straight with you: AI agents are genuinely bad at originality over time. After about six months of running this workflow, I noticed my designs were converging toward a house style — bold, neon, flat, centered — because that's what my prompt template rewards. The agent amplifies my own biases. If I want something that doesn't look like "an AI t-shirt," I now force a monthly break where I sketch by hand and only use the agent for cleanup and upscaling. My best-selling design of the last quarter came from a hand-drawn doodle I scanned and vectorized with an agent's help, not from a generated image. The agent is a power tool, not a replacement for taste.

## If You're Starting From Zero

Don't buy a GPU first. Rent one by the hour for your first ten batches and learn the workflow before committing to hardware. Keep your prompt template rigid, reject liberally, and never let the agent pick your final approved designs. Budget at least two hours per week for manual review even if the generation takes eight minutes — that ratio is what separates a real shop from a spammy one.
