# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand shop, and for the last year my best-selling designs have come from a workflow I never would have predicted: letting three specialized AI agents argue with each other before anything touches a mockup. The agent setup takes about 45 minutes to build once, and after that a single design moves from blank brief to production-ready file in roughly 12 minutes.

Here is the exact stack and sequence.

## The Three Agents

I use three agents with distinct jobs, each with a narrow system prompt and a temperature set low enough to stay consistent.

1. Trend Scout — temperature 0.3. Fed a niche and a price point, it returns 10 theme directions with a one-sentence rationale and a rough audience. I do not ask it for designs. Designs from this stage are always vague.
2. Style Spec Writer — temperature 0.2. Takes one theme and outputs a concrete art brief: palette (hex codes), typography style, composition (centered, left-chest, all-over), print method (DTG, sublimation, embroidery-ready), and a negative list of what to avoid.
3. Prompt Engineer — temperature 0.4. Turns the brief into 4 distinct image-generation prompts, varying one variable at a time so I can A/B test.

I run them as chained calls in a simple script, but the same thing works in any tool that supports sequential prompts. The key is that no single agent is trusted to produce a final image. Each one only produces a structured handoff to the next.

## The Numbers That Matter

- 4 prompts per brief, 2 images per prompt = 8 candidates per theme.
- I kill 6 of them in under a minute. The two survivors go to mockup.
- Mockup on 3 shirt colors (black, off-white, heather gray) and 2 garment types (tee, hoodie). That is 6 mockups per design, and I batch them in one session.
- Time from brief to listed product: 12 minutes if nothing needs manual cleanup, 25 if a design needs vector tracing.
- My hit rate, defined as a design selling at least one unit in 30 days: about 1 in 4. That is up from roughly 1 in 9 when I designed everything by hand.

## The Workflow Step by Step

First, I give the Trend Scout a niche and a price point. Example input: "niche: trail running, price point: $28 retail, audience: 25-40." It returns themes like "topographic contour lines with a single summit marker" and "minimalist elevation profile as a horizon line." I pick one. I do not overthink this step; the agent is better at pattern-matching what sells than I am.

Second, the Style Spec Writer converts that theme into something a generator can actually follow. A real spec looks like this:

- Palette: #1a1a1a, #f2efe9, #c45a3a (single accent)
- Typography: condensed sans, uppercase, tracked wide
- Composition: left-chest, 4 inch wide, 2 inch tall
- Print method: DTG on dark garments, DTG on light
- Negative list: no gradients, no photographic elements, no more than 3 colors, no text over 6 words

That negative list is the most valuable part. Without it, generators drift toward busy, unsellable art.

Third, the Prompt Engineer produces 4 prompts. Each prompt changes exactly one thing: subject framing, background treatment, texture, or typography weight. Everything else stays identical. This is what makes the A/B test meaningful instead of just noisy.

Fourth, I generate images. I use whatever generator I have credits for that month; the model matters less than the spec discipline. I evaluate the 8 outputs against the negative list first. Anything violating a negative gets cut immediately, no debate.

Fifth, survivors get mocked up. I keep a locked template file with my 3 shirt colors and 2 garment types, and I drop the design in. I check two things: does the design read at thumbnail size, and does the accent color survive on heather gray. If either fails, I kill it.

Sixth, listing. Title, tags, and description come from a fifth small prompt that takes the spec and writes SEO copy. I edit the tags by hand because the agent over-stuffs them.

## The Honest Limitation

Here is what this workflow does not solve. The agents are excellent at producing competent, on-spec designs, but they do not produce distinctive ones. Every design that has broken into my top 10 percent of sellers came from a manual tweak I made after the agent pipeline finished: a slightly off-center placement, an unexpected color swap, a hand-drawn texture layered over the generated base. The agents get me to a safe baseline cheaply; the differentiation still has to come from a human eye. If you run this workflow and publish exactly what the agents hand you, you will get steady sales and zero standouts. Plan for that.

## If You Want to Start Today

Build the three agents with narrow prompts before you touch any generator. Spend an hour writing the negative lists for your niche. That single hour saved me more failed designs than any tool upgrade I have made. Then run 10 briefs through the chain in one sitting, mock up the survivors, and list everything in a single batch. The batching is what makes the time math work.# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand shop, and my best-selling designs have come from a workflow I never would have predicted: letting three specialized AI agents argue with each other before anything touches a mockup. The agent setup takes about 45 minutes to build once, and after that a single design moves from blank brief to production-ready file in roughly 12 minutes.

Here is the exact stack and sequence.

## The Three Agents

I use three agents with distinct jobs, each with a narrow system prompt and a temperature set low enough to stay consistent.

1. Trend Scout — temperature 0.3. Fed a niche and a price point, it returns 10 theme directions with a one-sentence rationale and a rough audience. I do not ask it for designs. Designs from this stage are always vague.
2. Style Spec Writer
