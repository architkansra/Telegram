# AI agents tee design

# How I Design AI Agent Tees That Actually Sell on Print-on-Demand

I spent four months last year running a small print-on-demand shop that sold only AI-agent-themed t-shirts. Nothing else. The shop did $2,400 in its best month and $340 in its worst, and the difference between those two months came down to one thing: whether the design read as a real product or as a meme screenshot. This is the workflow I settled on after burning through about $180 in test prints.

## The Design Rule I Wish I'd Known First

Every shirt that sold had one trait in common: it looked intentional at arm's length. The shirts that flopped looked like a sticker someone slapped on a blank. That sounds obvious, but it's the single filter I apply before anything else. I hold the mockup at phone-screen distance and squint. If I can still tell what the design is, it ships. If it turns into noise, it goes back.

The reason this matters specifically for AI agent themes is that most of them lean on tiny UI elements — terminal prompts, code snippets, chat bubbles. Those shrink to nothing on fabric. My fix is to treat the agent's *icon* or *name* as the hero element and let the code-like details be background texture only.

## My Tool Stack

- **Midjourney v6** for base imagery. I generate at 2:3 aspect ratio, upscaled.
- **Photoshop** for cleanup, halftoning, and color reduction.
- **Printify** for fulfillment, using the Bella+Canvas 3001 as the default blank.
- **Placeit** for mockups, though I've started using free Canva mockups for testing.

I tried Canva's AI image generator for a week and abandoned it. The outputs were fine for social posts but the resolution artifacts showed up on the 12x16 print area. Not worth it.

## The Prompt Structure That Works

I don't use vague prompts like "cool robot shirt design." I use a template that forces structure:

> [subject], [art style], [color palette limited to 3 colors], [background treatment], t-shirt graphic design, centered composition, clean edges, high contrast, no text

Example that produced my best seller:

> friendly anthropomorphic AI assistant robot, flat vector illustration, teal and charcoal on cream, subtle grid pattern background, t-shirt graphic design, centered composition, clean edges, high contrast, no text

The "no text" at the end is doing real work. AI image generators love adding nonsense lettering, and printing nonsense lettering is how you get returns.

## Color Palette Rules

I limit every design to three colors, and one of those three is always the shirt color itself. So a black shirt gets a design with two ink colors. This keeps print costs down and prevents the muddy look that happens when you throw six colors at a DTG printer.

My current rotation:
- Charcoal shirt + sage green + off-white
- Cream shirt + navy + rust
- Black shirt + electric teal + gray

I avoid pure white ink on dark shirts now. It cracks after about ten washes and generates negative reviews. Off-white holds up better and looks softer in person.

## Typography (When I Use It)

Text is where most AI agent tees fail. I only use text when it's short and human-readable: a single word, a short phrase, or a recognizable command. "Hello World" works. "Initialize consciousness" sounds like a motivational poster.

Font rules I follow:
- Sans-serif only. I use Inter or Space Grotesk.
- Minimum 1.5 inch letter height for the main text.
- Kerning tightened by about 30 from default.
- Text goes above or below the graphic, never overlapping it.

I once printed "sudo make me a sandwich" and it sold twelve units in a month. Simple joke, clear execution, no pretension.

## Halftoning and Print Prep

DTG printing handles gradients poorly. I convert everything to halftone dots in Photoshop using Filter > Pixelate > Color Halftone with a screen angle of 45 degrees and a maximum radius of 8. This gives me that vintage print feel and also hides the AI artifacts that sometimes sneak into Midjourney outputs.

Before uploading to Printify, I check:
- Resolution at 300 DPI minimum at final print size
- Transparent background, no white box
- PNG format, under 25MB
- Design fits within the safe zone (I keep a 1-inch margin from all edges)

## What I'd Do Differently

I spent two months designing without validating. I made thirty designs before I ran a single ad or posted to a community. When I finally posted mockups to a Reddit server about AI tools, three designs got immediate interest and the rest got nothing. I should have posted mockups after making five designs, not thirty. The feedback would have saved me about $90 in wasted test prints.

## The Honest Limitation

DTG print quality varies by print provider, and I cannot control this. The same design printed by two different Printify providers comes out noticeably different in color saturation. I now order a single test print from every new provider before listing anything. That's $14 per test, which eats into margins but prevents the one-star reviews that kill a listing's ranking.

## A Starting Workflow for This Week

If I were starting today, here's the sequence:

1. Pick one color palette from the three above.
2. Generate ten Midjourney images using the prompt template.
3. Halftone and clean up the best three.
4. Post mockups to one relevant community before printing anything.
5. Order one test print of the winner.
6. List it.

That's roughly three hours of work spread across a weekend, plus $14 and the wait time for the test print. The designs that survive this filter are the ones that sell. The ones I fall in love with at the generation stage usually flop. Trust the community feedback over your own taste.
