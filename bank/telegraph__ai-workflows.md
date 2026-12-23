# AI workflows

# The AI Workflow That Actually Stuck: Three Steps, Two Tools, Zero Hype

I tried the "AI does everything" approach for a while. It didn't work. The outputs were confident, well-formatted, and subtly wrong in ways that took longer to fix than starting from scratch. So I stopped asking AI to finish work and started asking it to do the parts I'm worst at: blank-page paralysis, structure, and the second draft.

Here's the workflow I've settled into. It's boring. That's the point.

## Step 1: The Brain-Dump Prompt (10 minutes)

I never ask AI to "write an article about X." I ask it to interview me. My prompt looks roughly like this:

> "You're interviewing me about [topic]. Ask me 8 questions, one at a time, that force me to commit to specific claims, numbers, and personal experience. Don't let me stay vague. Push back if I answer with generalities."

Then I answer in voice or typing, badly, with half-formed thoughts. The AI doesn't write the piece here. It just makes me say things I wouldn't have said on a blank page. I've found that 8 questions is the sweet spot — fewer and I don't cover the topic, more and I start repeating myself.

The output of this step is a messy transcript. I keep it.

## Step 2: Structure Before Prose (5 minutes)

Second prompt:

> "Here's my interview transcript. Propose three possible outlines for a 900-word piece. For each, give me the thesis in one sentence and the section headers. Don't write any body text."

I pick the outline that sounds most like something I'd actually want to read. Usually it's the second one. Then I ask it to expand only the section headers into bullet points of what each section must contain — claims, examples, the one limitation.

Key discipline here: I do not let it write prose yet. Every time I skip this step and go straight to drafting, I end up with a piece that sounds like every other piece on the internet.

## Step 3: The Human First Draft (45-90 minutes)

I write the draft myself, using the outline and bullets. This is the part that can't be delegated. The AI doesn't know which of my client stories I'm allowed to tell, which numbers I'd round down, which colleague I'd rather not quote directly. It also doesn't know my voice — and voice is the only thing that separates my writing from the noise.

What I *do* use AI for during drafting: I keep a second window open and ask narrow questions. "What's a concrete example of someone misusing a pivot table?" "Give me three ways to phrase 'this took longer than expected' that don't sound whiny." Micro-requests, not macro-requests.

## Step 4: The Critic Pass (10 minutes)

Final prompt, and this is the one that earns its keep:

> "Here's my draft. Act as a skeptical editor. Find: (1) every claim I make without evidence, (2) every place I hedge unnecessarily, (3) every sentence that could be cut without losing meaning. Be harsh. Don't rewrite — just annotate."

I accept maybe 60% of its suggestions. The other 40% are wrong because the AI doesn't know my audience — it'll flag a necessary technical detail as jargon, or suggest cutting a sentence that earns its keep in paragraph three. But the 60% it gets right are things I'd never have caught myself, because I'm too close to the draft.

## The Tools

I use two, deliberately. One for the interview and structure steps (I use Claude for this — it asks better follow-up questions and doesn't pad). One for the critic pass (I use ChatGPT here — it's more ruthless and less agreeable, which is what I want from an editor). I've tried doing all of it in one tool and the critic pass gets soft; the model starts protecting its own earlier suggestions.

I keep a text file of my prompts. Not a fancy prompt library — just a notes file I append to when something works. The interview prompt took about four iterations before it stopped producing generic questions.

## The Honest Limitation

This workflow is slower than "just ask AI to write it." A piece that AI could draft in two minutes takes me about two hours start to finish. The trade-off is that I can publish it under my name without flinching. The two-minute version, in my experience, needs at least an hour of fact-checking and voice-fixing anyway — and still reads like it came from a machine.

The other limitation: this only works for topics I already know. When I'm writing about something I don't understand, the interview step exposes it immediately, and no prompt fixes that. I have to go learn the thing first.

## What I'd Tell Someone Starting Out

Don't build a system. Build one prompt that solves one problem — the blank page, the weak structure, the soft edit — and use it ten times before changing anything. The workflow I have now is the third version of something I started with a single prompt and a sticky note. The compounding comes from repetition, not from cleverness.
