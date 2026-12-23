# Automation merch quote

# How I Build Automation Merch Quote Pins That Actually Get Saved

I run a small print-on-demand side that feeds Pinterest pins into a merch pipeline, and the highest-performing category by saves is automation-themed quote designs. Not hustle-culture slogans. Quiet, slightly dry ones about machines doing the boring parts. Think "I automated the tedious part" on a mug, or "Let the script handle it" on a tote. These pins don't go viral in clicks, but they get saved by engineers, ops people, and solo founders who later buy. That saved-to-purchase lag is the whole game, and it's why I treat each pin as a long shelf-life asset rather than a traffic grab.

## The Design System I Use Every Time

I keep a Figma file with three locked templates: a square 1000x1000, a tall 1000x1500, and a story 1080x1920. Every automation quote pin is generated from one of these, never from scratch. The template has:

- A two-color palette: off-white background (#F6F4EF) and near-black text (#1A1A1A), with one accent color per quote category (amber for developer quotes, slate blue for ops quotes, sage for founder quotes).
- One display font for the quote (I use Space Grotesk Bold) and one mono font for the small "merch available" line (JetBrains Mono).
- A 40px safe margin on all sides because Pinterest crops aggressively on mobile.
- A subtle grid or dot pattern at 4% opacity so flat backgrounds don't look like screenshots.

I export as PNG at 2x, which lands around 350-500KB per pin. Anything heavier and Pinterest's uploader chokes on batch runs.

## Quote Sourcing and the Rule That Keeps Me Out of Trouble

I maintain a Notion database of quotes. Roughly 60% are original lines I write, 30% are public-domain tech-adjacent sayings, and 10% are licensed short quotes under 15 words. I never pin anything longer than a sentence because long text fails on mobile thumbnail size. My rule: if the quote needs more than two lines at 48pt, it's not a pin, it's a product description.

I tag each quote with a persona (developer, ops, founder, maker) and a mood (dry humor, earnest, slightly sarcastic). That tagging drives which template variant and accent color I assign later.

## The Build Pipeline (About 40 Minutes Per Batch of 12)

1. Pull 12 quotes from the Notion database, filtered to ones not pinned in the last 90 days.
2. Drop them into a Figma plugin called Batch Studio that swaps text layers per variant. I run all three aspect ratios in one pass.
3. Auto-export with a naming convention: `quote-slug_aspect_persona.png`. Example: `let-the-script-handle-it_tall_dev.png`.
4. Run a small Node script that reads the filename and writes a CSV with title, description, link, and tags. The description is templated: quote + one sentence about the merch + a CTA line. I keep descriptions under 200 characters because longer ones get truncated in the feed.
5. Upload via Pinterest's bulk CSV import with a board destination per persona. I separate boards because mixed boards tank save rates in my experience.
6. Schedule pins 2-3 days apart using a scheduler at 9:15 AM in the target timezone. I avoid Monday mornings, which underperform for this audience.

## The Merch Link Strategy

The pin links to a landing page, not directly to a product page. The landing page shows the quote on 3-4 product mockups (mug, tee, tote, sticker) with one click to checkout. Direct-to-product links convert worse because buyers want to see options. I use a simple page builder and keep load time under 1.2 seconds; slower pages lose the click-to-purchase handoff entirely.

## One Honest Limitation

The whole system assumes the audience actually wants merch with these quotes on it, and that's the part I can't automate. Pins get saved by people who find the quote funny, but saved doesn't mean bought. My conversion from save to sale is low and inconsistent, and I've accepted that. What the pipeline does reliably is keep a steady drip of evergreen pins in front of a niche audience with near-zero marginal effort after setup. If the merch itself doesn't resonate, no amount of pin optimization fixes it. I've had quotes I loved get 400 saves and zero sales, and quotes I thought were throwaway hit 40 sales. The pins are the distribution layer. The product is the product.# Automation Merch Quote Pins: My Evergreen Pinterest System

I sell print-on-demand merch aimed at people who build and run automations — developers, ops folks, founders, solo consultants. The pins that consistently earn saves and clicks are not lifestyle shots or mockup carousels. They are text-first quote pins: a dry one-liner about automation on a clean background, linking to a product page. This piece is the exact system I use to produce them, batch them, and keep them working months after upload.

## Why Quote Pins and Not Mockups

Mockup pins look great and convert poorly for cold traffic. A mug on a desk tells the viewer nothing about why they should care. A quote pin tells them everything in 1.5 seconds: this is for people like me. The merch is the reward after the resonance. My rough ratio: for every 100 saves on a quote pin, I see 3 to 6 clicks to the store, and roughly 1 sale per 40-60 clicks depending on product price. Those numbers are modest, but they are stable, and stability is what makes a Pinterest channel worth maintaining.

## The Template Rules I Never Break

I work in Figma with one master file containing three frames: 1000x1000, 1000x150
