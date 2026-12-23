# AI agents tee design

# AI Agents Tee Design: How I Build Shirt Graphics Without a Design Degree

I sell print-on-demand shirts, and for the first two years I paid a freelancer $15-$40 per design. That worked until I needed fifty designs a month and the turnaround killed my listing pace. Now I run a small agent stack that takes a niche idea and spits out a print-ready graphic in about twelve minutes. It is not magic, and the output is not always usable, but it cut my cost per design to roughly $0.30 in API credits.

Here is the exact workflow I use, plus the one limitation that still makes me review every file before it goes live.

## The stack I actually use

Three tools, no more:

- **Claude** (Anthropic) for the brief and prompt writing. I give it the niche, audience, and shirt style, and it returns five prompt variations.
- **Midjourney v6** for the image generation. I tried DALL-E and Ideogram, but Midjourney's texture handling on fabric mockups is still the cleanest for me.
- **Canva Pro** for cleanup, sizing to 4500x5400px at 300 DPI, and adding transparent backgrounds.

Total monthly cost: roughly $30 for Midjourney Standard, $20 for Canva Pro, and whatever I spend on Claude API calls, usually under $5.

## Step 1: Build the brief with an agent

I do not write prompts from scratch anymore. I keep a Claude Project called "Tee Brief" with these instructions saved:

```
You are a t-shirt design prompt writer. Given a niche and audience,
produce 5 Midjourney prompts. Rules:
- Centered composition, single focal subject
- Flat vector or retro illustration style unless I specify otherwise
- No text unless requested (text in AI images usually breaks)
- Include "transparent background, isolated subject, high contrast"
- Keep prompts under 60 words
```

Then I type something like: "Niche: fly fishing. Audience: 45-60 year old men, Pacific Northwest. Style: vintage outdoor poster."

I get five prompts back. I pick two. The other three go in a backlog file.

## Step 2: Generate and curate

I paste into Midjourney with `--ar 4:5 --v 6.0 --style raw` for apparel. I generate 8-12 images per prompt, so roughly 20 images per niche session.

Here is the honest part: maybe 4 of 20 are usable. The rest have the usual AI problems - merged fish tails, six-fingered hands on human subjects, text that looks like alien scripture. I delete them immediately so I do not talk myself into using them later.

I upscale the 4 keepers in Midjourney, then download.

## Step 3: Clean up in Canva

This is where most people stop too early. Raw Midjourney output on a shirt looks amateurish. I do four things in Canva:

1. **Remove background** using Canva's background remover. Midjourney's "transparent background" prompt helps, but it is never actually transparent.
2. **Resize** to 4500x5400px, 300 DPI. Printify and Merch by Amazon both reject under 300 DPI.
3. **Add a bleed margin** - I extend the canvas 0.25 inches beyond the design edge so nothing clips during printing.
4. **Run the mockup test** - I drop the design onto a black, white, and heather grey shirt mockup. If the contrast dies on heather grey, I either darken the subject or drop that colorway from my listing.

## Step 4: Listing copy

I go back to Claude. Same project, different prompt:

```
Write a Printify listing title (max 60 chars), 5 bullet features,
and a 120-word description. Niche: [niche]. Tone: casual, outdoorsy.
Include care instructions.
```

I review and tweak, but it saves me about 15 minutes per listing.

## The limitation I will not pretend away

AI agents are bad at **text on shirts**. If your design needs "World's Okayest Fisherman," generate the graphic without text, then add the lettering in Canva using a real font. I learned this after printing 40 shirts with gibberish where the slogan should have been. Returns were brutal.

Also, the agent stack has no taste. It will happily generate a beautiful image of a trout that looks like it belongs on a corporate conference banner instead of a shirt. You still need to curate. Plan on a 20% keeper rate and budget your generation credits accordingly.

## My numbers after six months

- Designs produced per week: 35-45
- Time per design: ~12 minutes (was 90+ minutes with a freelancer)
- Cost per design: ~$0.30 in API credits
- Return rate on print quality complaints: under 2%, same as my freelancer era

If you try this, start with one niche and run 30 designs before expanding. The first ten will be garbage while you calibrate your prompts. That is normal and expected.
