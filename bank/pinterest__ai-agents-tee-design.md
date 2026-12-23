# AI agents tee design

# Designing Tees Around AI Agent Characters: My Workflow

I've sold roughly 340 shirts with AI agent themes over the past year, and the ones that move are never the "robot holding laptop" designs. They're the ones that treat the agent like a character with a job, a mood, and a tiny personality flaw. Here's the workflow I actually use.

## Pick the agent's role first, not its look

Before touching any tool, I write one sentence: "This is a research agent that reads too many papers and forgets to eat." That sentence drives everything. The role gives me posture, props, and expression. A drafting agent looks different from a monitoring agent, even if both are "AI." I keep a running list of agent roles in a notes app — about 60 of them — and I pick one per design session. One session, one character. Mixing roles in one shirt reads as clutter.

## Sketch the silhouette in 4 minutes

I open Procreate on an iPad and draw a 1024x1024 canvas. I spend no more than 4 minutes on a stick-figure silhouette: head shape, body proportion, one or two props. The point is proportion, not detail. If the silhouette doesn't read as a specific job at thumbnail size, I throw it out and pick a different role. Thumbnail readability is the filter — Pinterest shoppers decide in about a second.

## Generate the base with a tight prompt

I use Midjourney v6 with a prompt structured in this order:

```
character design, [role], [one physical trait], [one prop], [mood], 
flat vector style, 2-color limited palette, centered composition, 
thick clean outlines, white background, print-ready tee graphic
```

Example that sold well: "character design, research agent, oversized glasses, stack of papers, mildly overwhelmed, flat vector style, 2-color limited palette, centered composition, thick clean outlines, white background, print-ready tee graphic."

The "2-color limited palette" token is doing real work. Full-color AI outputs look muddy on cotton and expensive to print. Two colors keep unit costs low and the design readable from across a room.

## Vectorize and fix the hands

I drop the PNG into Vectorizer.ai, then into Illustrator. AI is bad at hands and at text, so I check both. About 7 out of 10 generations need hand redraws — I do them with the pen tool in 5-10 minutes each. I never let AI-generated text stay on a shirt; I retype it in a real font. My go-to is Space Grotesk Bold for agent names and Inter for small labels.

## The one honest limitation

The weakness in this workflow is consistency. If I want a returning character across five shirts — say, a recurring "QA agent" — the agent drifts. Same prompt, different face, different posture. I've tried seeds and reference images, and they help maybe 60 percent of the time. For a series, I now generate one strong base, vectorize it, and manually build variations from that single vector file. Slower, but the character stays the same character. That trade-off — speed versus consistency — is the real cost of building a brand around AI-designed tees, and it's why I still do 20 percent of the drawing by hand.
