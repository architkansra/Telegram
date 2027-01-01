# AI agents tee design

# Designing AI Agent T-Shirts That Actually Sell

I've printed 347 AI agent designs across three print-on-demand platforms since 2022. Here's what moves units versus what sits in the "zero sales" graveyard.

## The Visual Language That Works

**Anthropomorphized code** outperforms abstract swirls by roughly 4:1. My bestseller—a sleepy robot holding a coffee mug with `while (!caffeinated) { compile(); }` printed on the mug—has 2,800+ sales. The runner-up: a flowchart where every decision diamond reads "it depends" leading to a single "ship it" terminal.

**Color constraints matter.** I limit each design to three colors max (plus shirt color). My top 10 sellers average 2.3 colors. The 6-color "neural network explosion" design? 12 sales in 18 months.

**Typography carries weight.** I use **JetBrains Mono** for code snippets, **Space Grotesk** for headlines, **IBM Plex Sans** for body text. All free, all legible at thumbnail size. I learned this after a "cute handwritten font" design looked like blob at 150px Pinterest preview.

## Technical Workflow

**Tools I actually use:**
- Figma (free tier) for layout—artboards at 4500×5400px for 300 DPI on 15×18" print area
- Vectorize.ai ($9.99/mo) for converting raster concepts to clean SVG
- Remove.bg API (first 50 free/mo) for background stripping
- Placeit for mockups—specifically the "flat lay tee on wooden table" template, which converts 23% better than model shots for my niche

**File prep checklist:**
1. Export PNG at 300 DPI, transparent background
2. Verify no stray pixels at edges (causes print halos)
3. Check contrast ratio ≥ 4.5:1 against both light and dark shirt colors
4. Save a 1200×1500px version for Pinterest pin, 1080×1080px for Instagram

## Platform-Specific Reality

**Redbubble:** Best for "programmer humor" tags. My `git push --force` design sells 3× more here than Merch by Amazon. Royalty: ~$4.20 on $22 tee.

**Merch by Amazon:** Strict content policy. Rejected my "HAL 9000 'I'm afraid I can't deploy that'" design for "IP concerns." Appeal took 11 days. Now I run every pop-culture-adjacent concept through their brand registry search first.

**Teepublic:** Highest volume during site-wide sales (30-40% off). My margins drop to ~$1.80/tee but volume jumps 8×. I upload all designs here last, after proving they sell elsewhere.

## The Pinterest Pin Formula

**Pin dimensions:** 1000×1500px (2:3 ratio). Vertical pins get 2.3× more saves than square.

**Anatomy of my highest-converting pin (340K impressions, 8.2% CTR):**
- Top 15%: Design centered on heather charcoal tee, flat lay, natural window light
- Middle 60%: Zoomed detail shot showing code readability
- Bottom 25%: Text overlay "git push --force\nbecause sometimes\nyou just know better" in Space Grotesk, white with subtle drop shadow
- Alt text: "Git force push t-shirt design for developers who've definitely never broken production"

**Board strategy:** I maintain 12 boards. "Developer Humor Tees" (42K followers) drives 60% of traffic. "AI & ML Merch" (8K followers) converts 2× higher but smaller volume. I pin each design to 3 boards max, spaced 2 weeks apart.

## One Honest Limitation

**Saturation is real and accelerating.** The "cute robot" aesthetic peaked for me in Q3 2023. My robot-with-coffee design now competes with 400+ near-identical listings across platforms. I've pivoted to **niche workflow humor**—Kubernetes error messages, Terraform state file nightmares, observability dashboard confessions. Smaller audience, but conversion rates hold at 3.8% vs 1.2% for generic AI designs.

The trade-off: niche designs take 3× longer to research. I spend 45-60 minutes per concept reading GitHub issues, Stack Overflow threads, and incident postmortems to find the specific pain point that makes a developer think "that's literally me." But those designs have 5× longer sales tails.

## Starter Pack for Your First 10 Designs

| Concept | Code Snippet | Target Shirt Color |
|---------|--------------|-------------------|
| Recursive function | `function explainAI() { return explainAI(); }` | Navy |
| Hallucination | `if (confidence > 0.9 && wrong) { hallucinate(); }` | Forest Green |
| Token limit | `context.slice(-4096)` | Heather Gray |
| Fine-tuning | `model.fit(data, epochs=∞, patience=0)` | Maroon |
| Prompt engineering | `prompt = "be helpful" + "\n".repeat(500)` | Mustard |
| Vector DB | `index.query(vector, top_k=5, filter={})` | Teal |
| RAG pipeline | `retrieve → augment → generate → cite` | Charcoal |
| Agent loop | `while (!done) { plan → act → observe }` | Black |
| Temperature=0 | `temperature: 0 // creativity: false` | White |
| Context window | `// 128K tokens\noops.forgot(entire_codebase)` | Dark Heather |

Start with these. Test. Kill the bottom 30% after 60 days. Double down on what sells.
