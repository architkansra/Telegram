# AI agents tee design

# How I Design T-Shirts with AI Agents (And Where the Workflow Still Breaks)

I've made about 200 shirt designs this way. Maybe 40 sold consistently. Here's the actual process.

## The Stack I Actually Use

**Midjourney v6** for the base artwork. **ChatGPT-4** for prompt engineering and copy. **Canva Pro** for layout, typography, and print-file prep. **Printful** for fulfillment. That's it. I've tried Stable Diffusion, DALL-E 3, Leonardo, and a dozen upscalers. This combination gives me the highest ratio of usable files to time spent.

## Step 1: Niche Research That Isn't Guessing

I don't "follow my passion." I check **Merch Informer** and **Erank** for search volume versus competition. I look for keywords with 500+ monthly searches and under 2,000 competing listings. Recent winners: "retro camping aesthetic," "minimalist mushroom foraging," "vintage ski patrol." Losers: anything with "funny," "gift for," or trending IP adjacent.

I keep a spreadsheet. Columns: keyword, search volume, competition, average price, my design angle. Takes 20 minutes a week.

## Step 2: Prompt Templates That Produce Print-Ready Art

I don't type fresh prompts every time. I use a template system in a Notion database. Each template has locked variables: style, color palette, composition, negative prompts.

**Example template for "retro outdoors":**

```
/imagine [SUBJECT] in 1970s national park poster style, limited palette of [3 COLORS], halftone texture, centered composition, isolated on white --ar 4:5 --stylize 250 --v 6 --no text, watermark, signature, border, gradient, photorealistic, 3d render
```

Variables I swap: SUBJECT (bear, tent, compass, pine tree), 3 COLORS (burnt orange/cream/teal, mustard/olive/cream, rust/sage/ivory).

I generate 12 variations per subject. Usually 2-3 are clean enough to move forward.

## Step 3: The Cleanup Phase (Where Most People Quit)

Midjourney gives you art, not print files. I spend 5-15 minutes per design in **Photopea** (free browser Photoshop):

- Remove stray pixels with the magic wand at 32 tolerance
- Fix broken lines on halftone edges
- Separate colors onto individual layers for screen-print simulation
- Export 4500x5400px PNG at 300 DPI, transparent background

If a design takes more than 15 minutes cleanup, I kill it. That's my rule. The margin isn't there.

## Step 4: Typography That Doesn't Look Like AI Garbage

ChatGPT writes the copy. I give it: "Write 5 shirt slogans for [niche]. Tone: understated, slightly self-aware. No puns. Max 4 words each."

It returns things like:
- "Peak Bagger Since Never"
- "Wrong Trail Right View"
- "Map Said Left"

I set these in **Canva** using **Fraunces** (display) or **Space Grotesk** (sans). Two fonts max. Hierarchy: slogan large, tiny secondary text (est. date, coordinates, elevation) in 12pt. Kerning tightened to -10. Color pulled from the art palette—never pure black.

## Step 5: Mockups That Convert

I use **Placeit** for lifestyle shots (model wearing shirt in woods) and **Printful's built-in mockups** for flat lays. I test 3 thumbnails per design on Pinterest: one lifestyle, one flat lay, one detail crop showing texture. The detail crop wins 60% of the time.

Pinterest pin specs: 1000x1500px, 2:3 ratio. Title includes primary keyword. Description: 2 sentences, 3 hashtags max. Link goes to the Printful storefront product page, not the homepage.

## The Numbers

- Time per design: 35-50 minutes end-to-end
- Cost per design: $0 (tools are sunk cost)
- Average royalty per sale: $8-12
- Designs needed per consistent seller: ~5 (my hit rate)
- Monthly maintenance: 2 hours (refreshing pins, checking suppressed listings)

## The Honest Limitation

**AI agents cannot design for screen printing constraints.** They don't understand trap, choke, underbase, or max color counts. A design that looks perfect in RGB will cost $18 to print on a dark shirt because it needs 7 colors and an underbase. I've lost money on designs that sold well but printed poorly. Every file still needs a human who knows separations. If you don't know what "trapping" means, you will bleed margin on dark garments.

---

**Next step:** Pick one niche from your spreadsheet. Generate 12 variations on one subject. Clean the best two. List them. See what happens.
