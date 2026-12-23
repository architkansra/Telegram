# AI agents tee design

# Designing AI Agent T-Shirts That Actually Sell on Print-on-Demand

I've been running a small print-on-demand shop for three years, and the AI agent niche has become one of my most consistent revenue streams. The trick isn't just slapping a robot on a shirt — it's making designs that feel like inside jokes for people who actually work with autonomous agents. Here's my full workflow, from prompt to published listing.

## The Design Tools I Actually Use

I keep my stack simple and cheap:

- **Midjourney v6** for base imagery (paid plan, ~$10/month at the lowest tier)
- **Photoshop or Photopea** for cleanup and typography
- **Canva Pro** for mockups and listing graphics
- **Printify** as my fulfillment backend, connected to Etsy

I've tried DALL-E and Stable Diffusion for this niche, but Midjourney handles the "technical mascot" aesthetic — clean circuit lines, agent avatars with subtle expressions, isometric mini-robots — noticeably better. Your mileage may vary; I just stopped fighting it after six months of side-by-side testing.

## My 5-Step Design Workflow

### Step 1: Pick a Concept Category

I rotate through five categories that perform well:

1. **Agent roles** — "Research Agent," "Code Review Agent," "Email Triage Agent"
2. **Agent humor** — "Please don't make me do another summary" captions
3. **Minimalist icons** — single-color line art robots, ~3 inch wide
4. **Terminal aesthetics** — green-on-black monospace text designs
5. **Team shirts** — "Our Agents Work Harder Than We Do"

I keep a running Notion doc of 40-50 concepts. When one feels stale, I retire it and add three new ones.

### Step 2: Prompt Engineering for Tees

T-shirt prompts need different discipline than poster prompts. I always include these modifiers:

- "flat vector illustration style"
- "isolated on pure white background"
- "centered composition"
- "no text, no letters, no watermark"
- "clean lines suitable for screen printing"

My base prompt template:

```
[subject], flat vector illustration, [2-3 color palette], isolated on white background, centered, clean lines, print-ready graphic tee design, no text --ar 4:5 --v 6
```

I generate 4 variations per concept and pick the strongest. Generating more than that wastes credits without improving outcomes in my experience.

### Step 3: Cleanup and Prep (30-45 minutes per design)

This is where amateurs cut corners and professionals earn their margin:

- **Remove background** — I use Remove.bg for speed, then manual cleanup in Photoshop for edges
- **Vectorize** — Image Trace in Illustrator, or the free alternative Vectorizer.ai for simple flat art
- **Check minimum line width** — anything under 1.5pt will fill in during printing; I redraw thin lines
- **Color count** — I limit to 3-4 colors for screen print compatibility; DTG allows more but costs more
- **Resize to 14-16 inches wide** at 300 DPI — this is the sweet spot for adult tees

I always save a master PSD with layers intact and a flattened PNG for upload.

### Step 4: Mockup and Listing

Mockups sell shirts. I create 6-8 mockup images per design:

- Front-only on black, white, and heather gray tees
- Lifestyle mockup (person wearing, slightly cropped)
- Flat lay with subtle shadow
- Close-up detail shot

Canva's mockup templates work fine; I also keep a folder of purchased mockup PSDs from Creative Market (~$15-30 each, one-time cost).

For titles, I use a formula: **[Niche descriptor] + [Design type] + [Garment] + [Audience keyword]**. Example: "AI Agent Vector Graphic Tee for Developers."

Tags: I use all 13 Etsy tags, mixing broad ("AI shirt") and long-tail ("autonomous agent t-shirt for engineers"). I pull long-tail ideas from Etsy's search autocomplete — type "AI agent" and note every suggestion.

### Step 5: Pricing and Launch

My pricing ladder:

- **Standard tee**: $24.99
- **Premium (heavier fabric)**: $29.99
- **Hoodie variant**: $42.99

I launch new designs in batches of 5-7 on the same day. Etsy's algorithm seems to favor shops with consistent new listings, and batching gives me a small traffic bump for about a week. I've tested launching one at a time and batching consistently outperforms.

## The Honest Trade-Off

Here's what I don't love: **AI-generated art on apparel is a legal gray area that nobody has fully resolved.** Midjourney's terms grant you broad usage rights on paid plans, but copyright protection for AI-generated imagery remains unsettled in most jurisdictions. I've had two designs flagged by Etsy for "potential intellectual property concerns" — both were false positives triggered by the word "agent" in my titles, but they still cost me 4-7 days of listing downtime while I appealed.

My mitigation: I never prompt with artist names, I keep all prompt history as documentation of originality, and I run every design through a reverse image search before publishing. It's not bulletproof. If you're risk-averse, this niche may not be for you, or you should budget for occasional takedowns.

## Quick Numbers From My Last Quarter

- 23 active designs in the AI agent niche
- Average profit per shirt: $8-11 after Printify costs and Etsy fees
- Best performer: a "Code Review Agent" tee that sold 94 units in 90 days
- Worst performer: a too-clever abstract design that sold 2 units in 6 months before I retired it

The boring, literal designs beat the clever ones almost every time. Engineers buy shirts that signal identity, not art.

## Final Advice

Start with 5 designs, not 50. Test the mockup styles, learn your audience's taste, then scale. Most people over-invest in generation and under-invest in presentation. The design is 30% of the work; the mockup and SEO are the other 7
