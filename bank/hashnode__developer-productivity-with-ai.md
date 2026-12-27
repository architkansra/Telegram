# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Breaking Things)

I've been writing software professionally for a while, and like most developers, I've tried every AI coding tool that crossed my feed. Some stayed in my workflow. Most didn't. What follows is the distilled version of what actually moved the needle for me — not a feature list, but the specific ways I use AI day to day, with the friction points included.

## The Three Places AI Genuinely Saves Me Time

### 1. Writing tests I would otherwise skip

This is the single biggest win. Before AI, I wrote tests for happy paths and called it done. Now I paste a function into Claude or Copilot Chat and ask for edge cases: null inputs, empty arrays, boundary values, concurrent calls. The output isn't perfect — I still review and rewrite about a third of the generated assertions — but it surfaces cases I wouldn't have thought of, especially around off-by-one errors and type coercion.

My rough estimate: test coverage on new code went from ~40% to ~75%, and the bug rate in production on those modules dropped noticeably. The cost is that I spend 10-15 minutes reviewing generated tests instead of 45 minutes writing them from scratch. Net positive.

### 2. Untangling unfamiliar codebases

When I join a project or inherit a module, I used to spend hours tracing call chains. Now I use Cursor's codebase chat or paste relevant files into a long-context model and ask: "What does this function actually do, and what are its side effects?" I follow up with "What would break if I changed the return type?" This doesn't replace reading the code — I still read it — but it compresses the orientation phase from an afternoon to about 30 minutes.

The trick is being specific. "Explain this codebase" gets garbage. "Explain how the payment retry logic in `orders/processor.ts` interacts with the webhook handler, and list the database tables touched" gets something useful.

### 3. Boilerplate and mechanical refactoring

Renaming a field across 40 files. Converting a class component to a function component. Adding TypeScript types to a JavaScript module. These are the tasks where AI is almost embarrassingly good. I use Copilot's inline completions for the repetitive parts and review the diff in full before committing. I'd estimate this saves me 3-4 hours per week on a large migration.

## Where I Don't Use AI (And Why)

**Architecture decisions.** AI can generate a plausible system design, but it doesn't know my team's constraints, our existing infrastructure, or what we'll regret in six months. I've seen generated designs that look clean but introduce coupling that would cost us weeks to undo. I sketch architecture on a whiteboard with the team and use AI only to draft the RFC after the decision is made.

**Security-sensitive code.** Auth flows, input sanitization, crypto. I'll use AI to review these for obvious issues, but I write them by hand and have a second engineer check. AI confidently generates insecure patterns — SQL string concatenation, weak password hashing — and frames them with the same confidence as correct code.

**Debugging production incidents.** When something is on fire, I need to understand the actual state of the system, not a plausible narrative. AI tends to give me "here are five things that could cause this" when I need "here's what's actually happening." Logs and tracing first, AI only after I've formed a hypothesis to validate.

## The Workflow That Actually Stuck

After trying many setups, here's what I landed on:

- **Editor:** Cursor with Claude as the primary model, GPT-4o as fallback for speed on simple completions.
- **Chat:** A separate Claude window for longer reasoning — I find inline chat too cramped for multi-step problems.
- **Rules file:** A `.cursorrules` file (about 40 lines) specifying my stack, conventions, and "never do" list. This single change improved output quality more than any model switch. Things like "never use `any` in TypeScript," "prefer named exports," "use the project's existing error handling pattern in `src/lib/errors.ts`."
- **Commit discipline:** I never accept a multi-file AI change in one commit. I stage and review file by file. This adds 5 minutes and has caught several subtle bugs — wrong import paths, hallucinated function names, an AI that "fixed" a bug by removing the feature.

## The Honest Trade-off

The real cost of AI coding isn't the subscription fee. It's **skill atrophy**. I noticed after a few months of heavy Copilot use that my recall of API details and my ability to write certain patterns from memory had degraded. Not dramatically, but enough that I felt slower when AI was unavailable — on a plane, or when the service was down.

My mitigation: I deliberately write some code by hand each week. Small utilities, side projects, the occasional algorithm exercise. It's not about being a purist; it's about keeping the muscle memory intact so that when AI gives me something wrong, I can tell.

The other trade-off: **review fatigue**. AI generates a lot of plausible-looking code. Reviewing it carefully takes almost as long as writing it, and the cognitive load is different — you're pattern-matching for subtle errors instead of constructing logic. I've started setting a hard limit: if a PR has more than ~200 lines of AI-generated code, I split it or write part of it myself. Past that threshold, my review quality drops off a cliff.

## The Bottom Line

AI hasn't made me 10x. It's made me maybe 1.5x on the right tasks, and it's shifted *what* I spend time on — less typing, more reviewing, more deciding. The developers I know who get the most value treat AI as a fast, slightly unreliable junior dev: give it clear tasks, review everything, never trust the output blindly.

If you're just starting, skip the "which model is best" rabbit hole. Pick one tool, write a rules file with your conventions, and use it for tests and boilerplate for a month. Measure whether your actual shipped output changed. That's the only metric that matters.
