# AI agent workflows

# The Agent Workflow I Use to Ship a Week of Content in One Afternoon

I run a one-person content operation, and for a long time my bottleneck wasn't ideas — it was the mechanical middle of the process: research, outlining, drafting variations, formatting, and getting everything into the right channels. I tried AI early on and it helped with single tasks, but the real change came when I stopped treating it like a chatbot and started treating it like a small team of specialists with a defined handoff order.

This is the exact workflow I run now. It takes roughly two and a half hours from a blank calendar to five finished, human-edited pieces ready to schedule.

## The Shape of the Workflow

I think of it as four agents in sequence, each with a narrow job and a strict output format:

1. **Researcher** — gathers angles, sources, and quotes.
2. **Outliner** — turns research into a structure.
3. **Drafter** — writes a first pass per platform.
4. **Editor** — checks voice, accuracy, and formatting.

The reason this works is not the models. It's the contracts between steps. Every agent receives a structured input and returns a structured output, and I review between each step. Skipping the review is the fastest way to publish something that sounds like a press release written by a committee.

## Step 1: The Researcher

I give the researcher a single seed topic and a target audience. Its job is not to write — it's to return a compact research packet:

- Three to five angles, each with a one-line thesis.
- For each angle: two to three source references, a representative quote, and the counterargument.
- A short list of questions the audience actually asks about this topic, gathered from forums and comment sections.

I keep the output capped at roughly 600 words. Longer research packets don't produce better articles; they just produce more confident hallucinations. The researcher is allowed to say "I couldn't find a credible source for this claim" — and I'd rather see that line than a fabricated statistic.

Tool-wise, I use a model with web access for this step, but I disable its ability to write full sentences. I want bullets and links only. The discipline matters: if the researcher can write prose, it will, and then the downstream steps just polish its prose instead of doing their own work.

## Step 2: The Outliner

The outliner takes the research packet and produces a skeleton. I ask for:

- A headline and a one-sentence promise (what the reader will be able to do after reading).
- Section headers with a one-line description of each section's job.
- For each section: the key evidence it needs to cite, and a note on tone (tactical, reflective, or story-driven).
- A closing "so what" — the action the reader should take.

The outliner also flags where I need to inject personal experience, because no agent can fake a real anecdote. These flags become my writing assignments in the next step. I typically end up with three or four "human insertion points" per piece, which is the right amount — fewer and the piece feels generic, more and I'm basically writing it from scratch.

## Step 3: The Drafter

Here's where most people go wrong: they run one drafter for everything. I run three, because the platforms are different beasts:

- **Long-form agent** (newsletter/blog): 900–1,400 words, argumentative structure, embedded examples.
- **Short-form agent** (social posts): 280 characters and a thread version, punchy, one idea per line.
- **Repurpose agent**: takes the long-form piece and produces a script outline for a short video or podcast segment.

Each drafter gets the same outline but a different style card — a short document describing sentence length, vocabulary level, and structural preferences. My style card for long-form says things like "open with a concrete scene, not a thesis" and "no section longer than four paragraphs." The drafter doesn't always obey, but it obeys enough that editing is shaping, not rewriting.

I run all three in parallel. This is where the time savings actually show up — twenty minutes of generation instead of a full day of writing.

## Step 4: The Editor

The editor is the most important agent in the chain, and the one I'm most careful with. Its checklist:

- **Factual pass:** every claim, number, and quote must map back to a source in the research packet. If it can't, it gets flagged, not deleted.
- **Voice pass:** sentences that sound like a language model — "In today's fast-paced world," "It's important to note that," "Delve into" — get marked for rewrite.
- **Structure pass:** does the piece deliver on its one-sentence promise? If not, what's missing?
- **Platform pass:** length, formatting, and any platform-specific rules (character limits, link placement, hashtag count).

I do not let the editor auto-apply fixes. It produces a marked-up version with suggested edits, and I accept or reject each one. The editor is a second pair of eyes, not a decision-maker.

## The Human Insertion Points

Between steps three and four, I write the personal pieces myself: the opening scene, the failure story, the specific number from my own business. This takes about thirty minutes per long-form piece and it's the single highest-leverage half hour in the whole workflow. A piece with one real anecdote outperforms a piece with ten AI-polished arguments, in my experience, and I've measured this loosely by click-through and reply rates on my newsletter.

## The Honest Trade-Off

Here's the limitation I want to be straight about: this workflow produces solid, competent content at volume. It does not produce my best work. The pieces that have driven real audience growth — the ones people email me about months later — were all written entirely by hand, usually in a burst of frustration or excitement that no agent chain can replicate. I use this workflow for the 80%: consistent, useful, on-voice content that keeps the lights on. For the 20% that has to be genuinely original, I close the tabs and write.

The other trade-off is maintenance. Style cards drift, models update, and a workflow that worked in January quietly degrades by March. I re-audit the whole chain every six weeks or so, running the same seed topic through and checking whether the output still sounds like me. If it doesn't, I rewrite the style cards before touching anything else.

## If You Want to Try This

Start with just two agents: a researcher and a drafter. Get the contract between them clean — structured in, structured out, human review in between. Only add the outliner and editor once you trust the research-to-draft handoff. Adding agents before the handoff works is how you
