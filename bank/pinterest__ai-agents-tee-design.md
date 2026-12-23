# AI agents tee design

# Designing Print-on-Demand T-Shirts With an AI Agent Pipeline

I spent six weeks last winter building a small print-on-demand tee shop from scratch, and the part that ate most of my time was not design. It was the fiddly middle: turning a vague niche idea into a folder of print-ready files, mocked-up listings, and keyworded titles without drowning in tabs. I ended up wiring a three-agent workflow that does the boring glue work while I stay on art direction. Here is the exact setup, what it cost, and where it still breaks.

## The pipeline in plain terms

Agent one is the researcher. I give it a niche like "hikers who love dark humor" and it returns fifteen phrase candidates, each with an estimated search volume bucket (low/medium/high) pulled from a free keyword tool I export weekly. Agent two is the designer. It takes the chosen phrase and generates four to six vector-style concepts using a fixed prompt template I locked in: "flat illustration, two-color palette, centered, no gradients, print-friendly, 4500x5400px." Agent three is the publisher. It names files consistently, drops them into the right folder, and drafts listing copy with three bullet features and a 140-character description.

## My concrete numbers

- One design batch: 6 concepts, about 14 minutes of wall-clock time end to end
- Cost per batch: roughly $0.40 in API calls, mostly image generation
- Print-ready file size target: 4500 by 5400 pixels, 300 DPI, transparent background
- Folder naming convention: `niche_phrase_style_v1.png`
- Listings drafted per session: 6, each needing about 2 minutes of my editing

## Step-by-step how I run a session

1. I write the niche on a sticky note and feed it to agent one with the prompt: "Return 15 short phrases, max 4 words, no trademarked terms, ranked by likely buyer intent."
2. I delete anything too similar to existing listings in my store. This is manual and I do not skip it.
3. I pick three phrases and hand them to agent two with my locked template. I do not let it freestyle the prompt. Freestyling gave me gradients and tiny text that failed print checks.
4. I review the concepts on a calibrated monitor. I reject roughly half for composition or font readability at thumbnail size.
5. Survivors go to agent three for file naming, folder placement, and draft listing copy.
6. I manually upload and set prices. Agents never touch my store credentials.

## The prompt template I actually use

```
Flat vector illustration for t-shirt print. Phrase: "{phrase}".
Two colors only, high contrast, bold sans-serif or hand-drawn display font.
Centered composition, generous negative space, no gradients, no photographs.
Print area 14x16 inches. Output 4500x5400 PNG, transparent background.
Avoid trademarked characters, brand names, and copyrighted logos.
```

Changing "two colors only" to "three colors" dropped my approval rate from about 70 percent to 40 percent because print partners charge more and the designs looked busier at small sizes. I kept it at two.

## Where it still breaks

Honest limitation: the pipeline is blind to trademark risk. Agent one will happily suggest phrases that brush against protected slogans, and agent two has no opinion about whether a silhouette resembles a copyrighted mascot. I run every surviving phrase through a trademark search and a reverse image check before uploading. That adds about 10 minutes per batch and has saved me from two takedowns I am fairly sure would have happened. If I skipped that step, the whole system would be faster and legally fragile.

## One thing I would do differently

I would have started with a stricter rejection log from day one. I now keep a simple spreadsheet of rejected concepts with a one-line reason. After about 80 entries, patterns emerged: tiny text, low contrast on dark tees, and phrases that only work spoken aloud. That log is now fed back into agent two as a "do not repeat" list, and my approval rate climbed noticeably. The lesson is boring but real: the agents get better only when you feed them your taste, not when you ask them to be tasteful.
