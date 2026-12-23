# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Slows Me Down)

AI assistants now live inside my editor alongside the rest of my tooling, and after a couple of years of daily use I have a pretty honest picture of what they're good for. The short version: they're excellent at removing toil and mediocre at judgement. The rest of this piece is the long version, with the specifics that actually matter.

## The Setup I Actually Run

I keep the stack boring on purpose. Complexity in tooling eats the time AI is supposed to save.

- **VS Code with GitHub Copilot** for inline completions while I type. This is where most of the saved keystrokes come from.
- **Claude in a separate window** for anything that needs reasoning across more than one file: refactors, explaining an unfamiliar module, drafting a design note.
- **Aider in the terminal** when I want an agent to make a coordinated change across several files and then show me the diff before committing.

I deliberately do not run three different agents in parallel. Context switching between them costs more than the marginal speedup.

## Where AI Actually Pays Off

Four use cases, in order of value.

**1. Boilerplate and scaffolding.** DTOs, test stubs, migration scripts, config files. Copilot nails roughly eight out of ten of these on the first accept. The remaining two need small corrections. Net effect: a task that used to take an hour takes ten minutes, and the ten minutes is spent reading, not typing.

**2. Exploring unfamiliar APIs.** When I'm dropped into a codebase that uses a library I haven't touched, I paste a snippet of its docs into Claude and ask for a minimal working example against my actual data shape. This beats reading three pages of reference material to find the one relevant paragraph.

**3. Mechanical refactors.** Renaming across modules, extracting a function, converting a callback to async/await. AI handles the tedious part; I handle the review. The diff is usually right, and when it isn't, the error is obvious on inspection.

**4. Test generation.** AI is genuinely good at happy-path and boundary tests *if* I constrain it. I give it the function signature, the invariants, and a list of edge cases I care about. Without that constraint it produces tests that assert the implementation rather than the behavior, which is worse than no tests.

## Where It Slows Me Down

Here's the honest part. AI has cost me real time in three situations.

**Debugging subtle bugs, especially concurrency.** The assistant will confidently produce a fix that looks plausible and is wrong. Race conditions, ordering guarantees, off-by-one errors in async code — these are exactly the cases where the model's pattern matching fails silently. I now treat any AI-suggested fix for a concurrency bug as a hypothesis, not an answer, and verify it with a reproduction case before trusting it.

**Large, unfamiliar monorepos.** The context window is not the codebase. Unless I feed the relevant files in explicitly, the model invents module boundaries and function signatures that don't exist. I've learned to paste the actual files rather than describe them, and to ask "what does this code do" before asking "how do I change it."

**Over-confident wrong code.** The most expensive failure mode is code that compiles, passes the linter, and is subtly wrong. The review burden shifts from "did I make a typo" to "is this actually correct," and that second review is slower because the code looks finished. I've found I need to read AI-generated code more carefully than my own, not less.

## The Trade-Off I've Settled On

The honest limitation of this whole workflow: **speed upstream, verification downstream.** AI moves the bottleneck from writing to reading. That's a good trade for me — I'm faster at reading than writing — but it only holds
