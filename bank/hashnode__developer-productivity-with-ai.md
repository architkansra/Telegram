# Developer productivity with AI

# How I Actually Use AI to Ship More Code (Without Losing My Mind)

I've been writing software professionally for over a decade, and for the past couple of years AI has become a permanent fixture in my editor. Not as a magic oracle that writes my apps for me, but as a very fast, very confident junior developer who needs supervision. Used well, it roughly doubles my throughput on routine work. Used badly, it injects subtle bugs that cost more time than they save. Here's the exact setup and the rules I follow.

## The Stack I Settled On

I don't chase every new tool. I landed on three, and they cover 95% of my needs.

- **Cursor** as my primary editor. The inline autocomplete is genuinely good for boilerplate, and the chat panel is where I do most of the heavier lifting.
- **Claude** (via API and a small CLI wrapper I wrote) for anything that needs reasoning across multiple files or a long context. I pipe entire modules into it when refactoring.
- **GitHub Copilot** only as a fallback in VS Code when I'm on a machine that doesn't have Cursor. It's fine, but the autocomplete is less context-aware in my experience.

That's it. I stopped trying new coding assistants after I noticed I was spending more time evaluating tools than writing code.

## What I Actually Delegate

The biggest productivity gains didn't come from asking AI to "build a feature." They came from narrowing the task to something mechanical.

**Tests.** This is the single highest-ROI use. I write the function, then prompt: "Write unit tests for this function covering happy path, null inputs, and boundary values." I get a draft in seconds, fix the one or two assertions that are wrong, and move on. I estimate this saves me 30-45 minutes per module.

**Boilerplate and plumbing.** Express route handlers, form validation schemas, SQL migrations for simple column additions, Dockerfile tweaks. Anything where the pattern is well-established and the risk is low.

**Refactoring with a clear spec.** "Rename this concept across the codebase and update all call sites." I still review the diff line by line, but the tedious find-and-replace work is done.

**Documentation drafts.** README sections, JSDoc comments, API endpoint descriptions. I always rewrite the prose, but starting from a draft beats starting from a blank page.

## My Prompting Rules

Vague prompts waste time. I follow four rules:

1. **Paste the relevant code.** Never assume the model remembers your codebase. I select the function, the types it depends on, and the test file, then prompt.
2. **State the constraint.** "Do not change the public signature." "Keep this under 50 lines." "No new dependencies." Constraints prevent drift.
3. **Ask for a diff, not a rewrite.** "Show me only the changed lines" keeps the output reviewable. A full-file rewrite makes me nervous and usually introduces regressions.
4. **Request an explanation of trade-offs.** "What are two alternative approaches and their downsides?" This forces the model out of autopilot and surfaces options I might not have considered.

## The Review Step I Never Skip

Every AI-generated block goes through the same checklist before I commit:

- Does it compile? (Obvious, but you'd be surprised.)
- Does it handle the null/empty/error case? AI defaults to the happy path.
- Are there hardcoded values that should be config? Constants, timeouts, magic strings.
- Does it match the existing code style in this repo? Naming conventions, error handling patterns, logging format.
- Is there a simpler version? AI loves abstraction. Half the time I delete a wrapper class it generated and inline the logic.

I treat AI output like a pull request from a colleague I trust but don't blindly merge.

## Where It Falls Apart

I want to be honest about the failure modes, because they're not rare.

**Hallucinated APIs.** The model will confidently call a method that doesn't exist, especially in less popular libraries or older versions of a framework. I've been burned by `lodash` utilities and obscure Node APIs. I now verify any unfamiliar method against the actual docs or a quick test before relying on it.

**Context rot in long sessions.** After 20+ messages in a chat, the model starts forgetting constraints I set earlier. It will reintroduce a pattern I explicitly told it to avoid. I reset the conversation and re-paste the key constraints every 15-20 messages.

**Over-engineering.** Left unchecked, AI produces more code than necessary. Extra interfaces, extra layers, extra configuration. I've started adding "prefer the simplest solution that works" to my system prompt, which helps but doesn't eliminate it.

**False confidence in tests.** AI-generated tests often assert that the code does what the code does, rather than what it should do. They pass, but they don't catch regressions. I write at least the edge-case tests myself.

## A Concrete Workflow Example

Last week I needed to add pagination to an existing list endpoint. Here's roughly how it went:

1. Selected the route handler and its service function, pasted into Cursor chat.
2. Prompt: "Add cursor-based pagination. Keep the existing response shape but add `nextCursor` and `hasMore`. Do not change the DB schema. Show diff only."
3. Got back ~40 lines of changes. Reviewed them. Caught a SQL injection risk in how it interpolated the cursor. Fixed it.
4. Asked for tests. Got 8 test cases. Two were redundant, one used a non-existent assertion. Kept 5, rewrote 2.
5. Total time: about 45 minutes. Without AI, this was a 2-3 hour task for me.

That ratio holds for similar-sized tasks. AI doesn't make hard problems easy; it makes the mechanical parts fast so I can spend my brain on the parts that actually need it.

## The Trade-Off I Accept

The honest limitation: I've become slightly slower at writing code from a blank file by hand. Muscle memory for syntax, import paths, and boilerplate has atrophied a bit. If I'm on a flight with no internet, I feel it. I've started doing one "manual" coding session a week
