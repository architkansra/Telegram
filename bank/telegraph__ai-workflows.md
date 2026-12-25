# AI workflows

# The Three-Step AI Loop That Cut My Drafting Time in Half

I used to spend ninety minutes on a first draft. Now I spend thirty, and the thirty is mostly reading, not typing. The change wasn't a new tool. It was the order of operations.

For two years I used AI the way most people do: open a chat window, type a prompt, paste the output, then spend forty-five minutes fixing it. The output was always almost right and never usable. The problem wasn't the model. It was that I was asking it to do the whole job in one shot, which meant it had to guess my structure, my audience, and my voice all at once.

Now I split the work into three passes, each with a different prompt and a different goal. I'll walk through them with a real example: a 1,200-word explainer on compound interest for a personal-finance newsletter.

## Pass one: skeleton, not prose

I never ask for a full draft first. I ask for an outline with one sentence per section and a stated reason each section earns its place. My prompt looks like this:

> "Outline a 1,200-word explainer on compound interest for newsletter readers who understand basic arithmetic but have never invested. Give me 5-7 sections. For each, one sentence on what it covers and one sentence on why it comes at that point in the piece. Do not write prose."

The output is a skeleton I can edit in two minutes. I delete sections, reorder them, and add the one thing the model always misses, which in this case was a worked example with real dollar amounts. Once the skeleton is mine, I move on. This pass takes about five minutes including editing.

## Pass two: section by section, with constraints

This is where the time savings live. I feed the approved skeleton back in one section at a time, and each prompt carries three constraints: the audience, a word budget, and a tone cue. Example:

> "Write section 3 of this outline. Audience: adults with basic math, no investing background. Word budget: 180. Tone: plain, slightly skeptical, never cheerleading. Section must include a worked example with $500 principal at 6% annual. Do not write an intro or outro. Do not use bullet points."

The constraints matter more than the model. Word budget stops runaway paragraphs. The "do not write an intro or outro" instruction stops the model from padding. Tone cues like "slightly skeptical" beat generic adjectives like "engaging." I run each section through once, read it, and either accept or ask for one rewrite with a specific fix. Average: forty seconds per section, six sections, four minutes total.

## Pass three: assembly and the voice pass

I paste all sections into one document in order and read it straight through once. This catches the seams, the places where section 2 assumes something section 4 explains, or where the same phrase appears twice. Then I do the voice pass by hand: I rewrite the first paragraph and the last paragraph completely, and I fix any sentence that sounds like a press release. The model is good at the middle of things and bad at endings. I've accepted this.

Total time: roughly twenty-five to thirty minutes for a piece that used to take ninety. The honest number is closer to thirty because I'm not counting the reading time, which is real work even if my fingers aren't moving.

## The part that doesn't transfer

Here's the limitation I promised. This loop works because I already know what a good version of the piece looks like. I can reject a weak section in ten seconds because I can see the weakness. When I've tried the same loop on topics I'm learning rather than teaching, the output degrades sharply. I stop catching errors, I accept plausible-sounding wrong numbers, and the final piece reads confident and incorrect. The workflow is a drafting accelerator, not a knowledge substitute. If you can't fact-check the output yourself, the time you save writing gets spent later explaining yourself to your readers. I learned that the hard way on a tax piece I shouldn't have written.

The loop also has a hidden cost: you have to hold the whole structure in your head across three passes. On days when I'm tired or interrupted, I skip pass one and go straight to asking for a full draft, and I always regret it. The discipline is the product. The model is just the typist.
