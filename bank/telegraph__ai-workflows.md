# AI workflows

# The AI Workflow That Actually Stuck in My Week

I spent three months rebuilding how I use AI before I stopped treating it like a search engine. The shift was small: instead of prompting and moving on, I started chaining tools together so each output became the next input. That sounds obvious written down, but in practice most people still copy-paste between tabs and lose context. Here is the exact stack I use for article research, drafting, and editing, with the friction points included.

## The three-stage pipeline

**Stage 1 — Research with Perplexity.** I start every piece in Perplexity Pro, not ChatGPT, because Perplexity returns cited sources I can verify. I run three queries: a broad topic query, a "counterarguments to [thesis]" query, and a "data or studies on [specific claim]" query. I paste all three result sets into a single notes document with the sources still attached. This takes about 12 minutes and gives me a fact base I trust more than anything a model generates from memory.

**Stage 2 — Outlining with Claude.** I feed the notes document into Claude with a prompt that asks for a structured outline with H2s, supporting points, and a suggested lead angle. The key instruction I give is "do not write prose, only outline." If I let it draft paragraphs here, the final piece reads like every other AI article. I spend five minutes editing the outline before moving on.

**Stage 3 — Drafting in sections.** I draft each H2 separately in Claude, feeding it the relevant research notes plus the approved outline. One section at a time. This keeps the output tight and prevents the model from drifting into filler. I paste each section into my editor, read it aloud, and rewrite anything that sounds like a press release.

## The editing step most people skip

After the full draft exists, I run it through a separate pass focused only on specificity. I ask: does every claim have a number, a named source, or a concrete example? If a sentence could be dropped into any article on the internet, I rewrite it. This pass takes longer than the drafting. It is also where the piece becomes mine.

## The honest limitation

This workflow is slower than prompting once and publishing. A 1,200-word article takes me roughly 90 minutes end to end instead of 30. The trade-off is that the output holds up on re-read weeks later, which matters when the piece carries my name. If you need volume over depth, this stack will frustrate you. If you need one piece that does not sound like it was written by a committee of autocomplete engines, the extra hour is worth it.
