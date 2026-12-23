# AI agents tee design

# AI Agents Tee Design: How I Build Sellable Shirt Graphics With an Agent in the Loop

I design t-shirts for print-on-demand, and about a year into doing it manually I started routing the repetitive parts through an AI agent. Not to replace taste, but to kill the blank-canvas stall. This is the workflow that actually ships shirts.

## What "agent" means in my workflow

I use a single agent with three chained jobs: brief expansion, image generation, and asset prep. It takes a one-line concept like "retro surf van with desert sunset" and returns a prompt pack, four candidate images, and a sized export plan. I still pick the winner and fix the details. The agent is the intern; I'm the art director.

## Step 1: Lock the brief before touching pixels

I fill a four-field brief and paste it into the agent:

- **Niche**: who wears it (e.g., "camping dads, 30-45")
- **Vibe**: one adjective ("vintage", "minimal", "loud")
- **Subject**: one noun or scene
- **Avoid**: what not to include ("no text, no people, no copyrighted characters")

This matters because agents hallucinate. A vague brief like "cool mountain shirt" gives me clipart elk and clipart mountains. Specificity is the whole game.

## Step 2: Generate with constraints that print shops need

My agent's image prompt template always appends these technical constraints:

- "flat vector style illustration, clean edges, no gradients in fine lines"
- "centered composition, isolated on transparent or solid white background"
- "no text, no watermark, no signature"
- Output at 4500 x 5400 pixels (15 x 18 inches at 300 DPI)

I generate in batches of four, then reroll the best twice. That's eight candidates total per concept. Anything more is diminishing returns; anything fewer and I settle.

I keep two models in rotation: one for illustrative work, one for flat graphic work. The illustrative model handles scenes; the flat model handles icons and badges. Swapping models per brief beats forcing one model to do everything.

## Step 3: The human pass (where shirts are actually saved)

This is the part I never skip. I open the winner in my editor and do four things:

1. **Check the edges.** AI images love fuzzy borders. I threshold or vectorize depending on the print method. For DTG I keep PNG; for screen print I convert to vector in Illustrator or Inkscape.
2. **Kill the text.** If any lettering survived generation, I delete it. AI lettering is almost always misspelled or subtly wrong. I add type later in the editor with a licensed font.
3. **Fix the focal point.** Agents center things too perfectly. I nudge the main subject slightly off-center and add a subtle background shape (arch, badge, or banner) to give it a frame. This is what makes it read as designed, not generated.
4. **Reduce colors.** I cap at four colors for screen print and eight for DTG. The agent does not respect color budgets; I do.

## Step 4: Typography and the 30-pixel rule

I add text only after the art is locked. Font choice rules I follow:

- Display fonts for titles, 72pt minimum at print size
- Body or tagline text must survive at 30 pixels tall in the final mockup or it gets cut
- Tracking (letter spacing) slightly looser than default; tight kerning breaks up on fabric
- Never use more than two typefaces

I test every design in grayscale. If it doesn't read in black and white, color won't save it.

## Step 5: Mockups and listing prep

I generate five mockup variants per design: front flat, folded, lifestyle, close-up, and a size comparison. The agent writes listing copy from the brief — title, five bullet points, and a short description with the niche keyword front-loaded. I edit the copy for voice and verify the keyword appears in the first 40 characters of the title.

File naming convention I use: `niche_subject_vibe_v03.png`. Version numbers matter when you have 200 designs.

## Pricing and margin check

I run a quick margin check before publishing:

- Print cost (base garment + print)
- Platform fee
- Target retail price
- Target: at least 40% margin after fees

If a design needs a premium garment to look good, I either cut the design or raise the price. No exceptions.

## The honest limitation

AI agents are bad at one thing that matters most for shirts: brandable, ownable marks. They produce competent images, not logos. Every design I ship still needs human decisions on composition, type, and color budget. The agent speeds up the middle of the process; it does not replace the edges where judgment lives. If I skip the human pass, my return rate and "looks like clipart" complaints both go up.

## Quick checklist before I hit publish

- 300 DPI at final print dimensions
- Transparent or correct background for the print method
- No AI text left in the image
- Colors reduced to budget
- Grayscale read test passed
- Five mockups ready
- Margin above 40%

That's the whole loop. Brief, generate, human-pass, type, mockup, price, ship. The agent handles the volume; I handle the taste.
