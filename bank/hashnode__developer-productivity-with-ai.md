# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Making It Worse)

When I first let an AI assistant into my workflow, I expected magic. What I got was a tool that is genuinely useful in three specific places and actively harmful in two others. After about a year of daily use across real projects, here is the honest split.

## Where it actually saves me time

**1. Boilerplate I've written fifty times before.** CRUD endpoints, form validation, migration scripts, test scaffolding. I'll paste a signature and say "write the handler for this, follow the pattern in the file below." It gets 80% right. I fix the other 20% in minutes instead of writing all of it from scratch. Measured roughly: a controller that used to take 40 minutes now takes 12.

**2. Explaining unfamiliar codebases.** Pointing it at a function and asking "what does this do, and what calls it?" beats grep-and-read for orienting yourself in new territory. I use it to generate a mental map, not to trust its conclusions.

**3. Rubber-duck debugging with a patient listener.** Describing a bug out loud (to the AI) often surfaces the answer before it replies. When it does reply, it sometimes suggests the actual fix. Sometimes it's wrong. But the act of explaining helps.

## Where it made me slower

**1. Anything requiring taste or judgment.** Architecture decisions, naming things, choosing between two trade-offs. The AI will confidently recommend one, and I've caught myself defaulting to its suggestion just to move on. That's how you end up with a design you can't defend in a code review.

**2. Edge cases it doesn't know about.** It will write code that works for the happy path and silently breaks on empty arrays, nulls, or weird Unicode. I now treat every generated snippet as if a junior wrote it: read it line by line, run it, then trust it.

## My actual workflow

I keep it on a second monitor, not inline in my editor. Inline autocomplete is too tempting — I accept too much without reading. Chat on the side forces me to copy, paste, and consciously decide what to keep.

I also write the skeleton myself. Function signature, types, return shape. Then I ask for the body. That constraint keeps the AI from inventing structure I'd have to unravel later.

## The one honest trade-off

The real cost isn't quality — it's attention. AI makes generating code nearly free, which means I generate more of it. More code means more to review, more to maintain, more surface area for bugs. I've started counting lines of code I *delete* as the real productivity metric. On a good week, that number is higher than lines added. That's the sign the tool is working.
