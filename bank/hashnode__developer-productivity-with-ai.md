# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I spent the first six months of using AI coding assistants doing it wrong. I'd prompt for entire features, accept whatever came back, and spend hours untangling generated code that almost worked. My commit history from that era is embarrassing. Since then, I've rebuilt my workflow around how these tools actually help, and my output roughly doubled without the quality drop I feared.

Here's what changed.

## The Setup That Stuck

I run three tools in parallel, each with a distinct job:

- **Cursor** for inline completions and multi-file edits inside my editor
- **Claude** (via API, not the chat UI) for architectural decisions and code review
- **Aider** for terminal-based refactoring across large codebases

Cursor handles the keystrokes. Claude handles the thinking. Aider handles the mechanical rewrites. Trying to make one tool do all three was where I lost time.

## The Specific Workflow

**1. Skeleton first, always.**

I write the function signature, the types, and a comment describing intent. Then I let Cursor fill the body. Acceptance rate on completions went from about 30% to roughly 70% once I started giving it this structure. Empty cursor = bad suggestions. Structured cursor = useful suggestions.

**2. One file at a time for reviews.**

I paste single files into Claude with a prompt like: "Find the three most likely bugs a reviewer would flag. Don't rewrite anything." This constraint matters. Without it, Claude rewrites entire modules and I lose the diff I actually needed to understand.

**3. Tests before trust.**

Every AI-generated function gets a test I wrote myself, before I run the AI's version. This sounds slow. It isn't. Writing the test first forces me to understand the contract, and catching a subtle bug in a generated function costs me about 4 minutes instead of 40 minutes of debugging later.

## Numbers From Last Quarter

I tracked this for 90 days across two projects:

- Average PR size dropped from 340 lines to 195 lines
- Time from ticket to merged PR dropped from 2.3 days to 1.1 days
- Bug reports on my PRs dropped from 4.2 per sprint to 1.8 per sprint
- Time spent writing boilerplate dropped from ~6 hours weekly to under 90 minutes

The bug number surprised me most. I assumed AI would introduce more bugs. It introduced fewer, because I review more carefully when I didn't write the code myself.

## Where It Actually Slows Me Down

Two places.

**Novel architecture.** When I'm designing a system I haven't built before, AI suggestions anchor me to patterns I already know. I've caught myself accepting a familiar but suboptimal shape because it felt "right" in the moment. For greenfield design work, I now close the autocomplete and sketch by hand first.

**Debugging non-obvious failures.** AI is great at "why is this null" and terrible at "why does this pass in staging but fail under load." The first is a syntax problem. The second is a systems problem, and the model confidently offers wrong answers with good-sounding reasoning. I've learned to stop asking and start instrumenting.

## The Uncomfortable Trade-off

My typing speed matters less than it used to. My reading speed matters more. I now spend about 40% of my coding time reading generated code rather than writing it, and I'm slower at reading than I was at writing. The net is still positive, but only because the generated code is mostly correct. If that ratio slipped below 80% accuracy, the whole workflow would invert and cost me time.

That threshold is personal and I check it monthly. I sample 20 random completions, count how many I accept unedited, and if the number drops below 16, I retrain my prompts or switch tools.

## What I'd Tell Someone Starting

Skip the "which model is best" debates. Pick one tool, use it for 30 days on real work, and measure your own numbers. The right tool is whichever one you've calibrated your prompts for. Switching tools resets that calibration and costs you a week.

And turn off autocomplete for the first hour of any complex problem. Think first, generate second. The AI is a compiler for your intent, not a substitute for having one.
