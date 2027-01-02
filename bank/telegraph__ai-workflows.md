# AI workflows

# The AI Workflow That Replaced My Three-Hour Content Sprint

I used to block out an entire afternoon for one long-form piece. Outline, draft, fact-check, rewrite, polish. By the time I hit publish I was fried and the next topic was already haunting me. These days the same piece takes me about forty-five minutes, and the difference is not a better AI model. It is a stricter workflow.

I will walk through the exact pipeline I run, the tools, the prompts I actually use, and the one place it still breaks.

## The pipeline at a glance

Five stages, each with a single job:

1. Brief extraction
2. Outline lock
3. Section drafting
4. Fact and voice pass
5. Final assembly

I do not skip stages. Skipping is how you get the generic, same-y output everyone complains about.

## Stage 1: Brief extraction

I start in a plain text file, not a chat window. I write three lines:

- Audience and their one problem
- The single claim I want them to remember
- The action I want them to take next

That is the whole brief. If I cannot fill those three lines in two minutes, I do not have a topic yet. I have a vibe.

## Stage 2: Outline lock

I paste the brief into my LLM with this exact instruction:

> Given this brief, produce an outline of 5 to 7 sections. Each section must have a one-sentence purpose. Do not write any content. Do not add an introduction or conclusion yet.

The constraint matters. "Do not write any content" stops the model from front-loading the essay and locking me into its phrasing. I read the outline, delete anything that does not serve the one claim, and reorder. Only after I am happy do I move on. This is the gate. Once the outline is locked I do not change it mid-draft.

## Stage 3: Section drafting

One section at a time. Never the whole piece. I paste one section's purpose plus the brief and ask for a draft of 150 to 300 words. I keep the word cap because without it the model pads.

My prompt template:

> Write only section [N] of this outline. Audience: [audience]. Goal of section: [purpose]. Constraints: concrete specifics, no filler, no "in today's world" opener. 150-300 words. Do not write other sections.

I read each draft immediately and either accept, reject, or ask for one revision. I never batch-accept. Batching is where voice dies.

## Stage 4: Fact and voice pass

This is the stage most people skip and it is the most important. I run two separate passes.

Fact pass: I ask the model to list every factual claim in the draft as bullet points with the source it assumes. Then I verify each one. Anything I cannot verify in thirty seconds gets cut or softened to "in my experience."

Voice pass: I read the whole piece aloud. Where I stumble, I rewrite. I also run a quick search-and-replace for the phrases I have banned from my own writing: "delve," "tapestry," "landscape," "it is important to note." The model loves those. I do not.

## Stage 5: Final assembly

Title, subheadings, a short intro of two or three sentences, a close with one next action. I add one concrete example or number somewhere in the body that only I could know, because that single detail is what makes the piece feel like a person wrote it.

## The numbers

On a typical 1,200-word article:

- Brief and outline: 5 minutes
- Drafting six sections: 20 minutes
- Fact and voice pass: 12 minutes
- Assembly and polish: 8 minutes
- Total: about 45 minutes

Before this workflow I averaged three hours. That is a fourfold speedup, and the quality did not drop because the workflow forces me to stay the editor.

## The honest limitation

The pipeline is fast only when the outline is good. A weak outline produces six well-written sections that do not add up to anything, and no amount of editing fixes a bad structure. I still spend more time on outlines than on any single stage, and I have thrown out outlines that took me twenty minutes to build. That is the trade-off: the speed is real, but it lives downstream of a slow, human, judgment-heavy step that I cannot delegate to the model. If you want the shortcut, there is not one. The shortcut is just doing the outline properly every time.
