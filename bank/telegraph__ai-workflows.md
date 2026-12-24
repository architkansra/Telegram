# AI workflows

# The Three AI Workflows That Actually Pay for Themselves

I run a one-person content business, and for a long time I treated AI the way most people do: as a faster search engine. I'd paste a prompt, get a draft, rewrite most of it, and move on. It took me about four months to realize that the real leverage isn't in the answers. It's in the loops.

This is the setup that changed my margins.

## Workflow One: The Research Compression Loop

Before touching a draft, I run a research compression pass. I collect five to eight source documents — competitor articles, forum threads, product docs, customer reviews — and feed them into a long-context model with a single instruction: produce a structured brief, not a summary.

The difference matters. A summary flattens everything. A brief preserves disagreement. My prompt asks for four sections: what the sources agree on, where they contradict, what numbers or specifics are cited, and what questions remain unanswered. That last section is the gold. It tells me what to research myself, which is where original value actually comes from.

The output runs about 900 words. I read it in six minutes, take notes on the gaps, and only then do I start writing. This single loop cut my research phase from roughly two hours to twenty-five minutes per piece, without touching the quality of the final argument.

## Workflow Two: The Draft-and-Diverge Method

I do not ask an AI to write my articles. I ask it to write three bad versions of my article.

The prompt is specific: "Write a 600-word draft arguing X. Then write a second draft arguing the opposite. Then write a third draft arguing that the question is wrongly framed." I set temperature high enough that the three versions don't sound alike.

None of them ship. What ships is the synthesis. I read all three, and my actual piece takes shape in the gaps between them — the point where draft one's evidence meets draft two's objection meets draft three's reframing. This is where I find the angle I would never have reached by staring at a blank page.

The cost is tokens. Three drafts at 600 words each is more expensive than one polished 1,800-word generation, and the first time I ran it I burned through a week's API budget in two days. I now cap it at three drafts, never four, and only for pieces above a certain length. For short posts, I skip it entirely and write from scratch.

## Workflow Three: The Editing Pass With a Constraint

The final pass is where most people lose the voice. They paste their draft and ask the model to "improve" it, which usually means "make it sound like every other AI article."

My editing prompt has three constraints, and they are strict:

1. Do not change the thesis or the ordering of arguments.
2. Flag sentences over twenty words and propose two shorter alternatives.
3. Identify any claim that is unsupported by evidence in the text, and mark it with a bracketed note.

That third instruction is the useful one. It catches the moment where I've asserted something I believe but haven't actually demonstrated — the exact failure mode that makes writing feel hollow. I accept maybe a third of the suggested rewrites and ignore the rest, but the unsupported-claim flags are almost always right.

## The Trade-Off I Don't Talk About Enough

Here's the honest part: these workflows work because I already know how to write. The AI amplifies judgment I've built over years. It does not substitute for it.

When I hired a junior writer and handed her the same prompts, the output was faster but flatter. The compression briefs were technically correct and missed the point. The divergent drafts produced three versions of the same mediocre idea. The editing pass caught grammar and missed voice. The tool was identical. The operator was not.

So my real investment isn't in the prompts or the API spend. It's in the judgment layer underneath — knowing which research gap matters, which contradiction is interesting, which sentence is actually too long. That takes practice, and no workflow shortcut replaces it.

If you're early in the learning curve, use these workflows as scaffolding, not as a replacement. Run the compression loop, but write your own briefs alongside it and compare. Generate the three drafts, but notice which one you reach for and why. Let the editing pass flag your unsupported claims, but sit with the discomfort of fixing them yourself instead of delegating the fix.

The tools are cheap. The judgment is the expensive part, and it's the part worth paying for.
