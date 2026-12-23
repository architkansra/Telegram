# AI workflows

# The AI Workflow I Use to Produce More Without Losing Quality

I run a small content operation. Articles, product descriptions, email newsletters — roughly thirty pieces a month across two niche sites. For a while I tried to write everything by hand, and it worked until it didn't. The bottleneck wasn't ideas; it was the mechanical middle of the process: outlining, drafting, formatting, and the first pass of editing. That's where I now use AI tools, and the results have been genuinely useful once I stopped treating them as magic.

The big lesson: AI output is only as good as the container you put it in. A vague prompt produces vague text. So I built a workflow with checkpoints, and each checkpoint exists because I failed without it.

## The Brief Before the Prompt

Every piece starts as a one-page brief in Notion. Not a title and a topic — an actual brief. It contains:

- The single question the piece must answer
- The reader I'm writing for, described specifically (e.g., "a freelance designer who bills hourly and is considering retainer pricing")
- Three points the piece must make, in order
- One concrete example or number I want included
- Target length, usually 1,200 to 1,800 words
- Tone notes: formal, conversational, technical, etc.

I fill this out myself. This takes ten to fifteen minutes and it is the highest-leverage part of the entire workflow. When I skip it — and I have tried — the AI produces something that reads like a competent Wikipedia article about nothing in particular.

## Outline First, Always

With the brief done, I ask the model to produce an outline: H2 sections with one-sentence descriptions of what each section argues. I do not let it draft the full article. Outlines are cheap to reject; full drafts are expensive to fix.

I read the outline against my brief. Does it answer the single question? Does it hit the three points? Usually it gets two of three right and invents a fourth point I didn't ask for. I edit the outline by hand, then feed the corrected version back in as the structure for drafting.

This single habit cut my revision time roughly in half. The model writes better when it's filling a known shape than when it's deciding the shape.

## Drafting in Sections

I draft section by section, not the whole piece at once. A 1,500-word article generated in one pass tends to drift: the intro promises one thing, the middle delivers another, and the conclusion apologizes for both.

For each section I include in the prompt: the section's one-sentence job, the brief's reader description, a relevant fact or example from my own notes, and a short sample of my writing voice (two or three paragraphs from a previous piece). That voice sample matters more than any other instruction. Without it, the output sounds like every other AI article on the internet.

I paste each generated section into the document, then immediately do a light edit: fix awkward transitions, delete filler, tighten sentences. Then I move to the next section. Total drafting time for a 1,500-word piece: about forty-five minutes.

## The Verification Pass

This is the step most people skip, and it's the one that has saved me from publishing errors.

After the draft is assembled, I run a separate prompt: "List every factual claim, statistic, or specific number in this text that would need a source to verify." The model returns a list, often twelve to twenty items. I then check each one. Roughly a third turn out to be invented or unverifiable — not always wrong, but not traceable to anything real.

I remove or replace those. If a number matters to the argument, I find a real source. If it's decoration, I cut it. This pass takes twenty minutes and has caught more errors than my human editors ever did.

## The Human Edit

The AI draft is a starting point, not a finished piece. My editing pass focuses on three things:

1. **Voice.** I add one personal anecdote or specific observation per piece. Something the model could not have generated: a client conversation, a mistake I made, a tool I tried that failed. This is what makes the
