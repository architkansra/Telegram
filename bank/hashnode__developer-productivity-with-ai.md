# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing the Craft)

I've been writing software for over a decade, and for the last two years AI tools have been sitting in my editor every single day. My throughput roughly doubled, but not the way the marketing demos suggest. The gains came from changing *where* I spend attention, not from letting a model write entire features while I sip coffee.

Here's the workflow that stuck, the numbers behind it, and the one trade-off I'm still not fully comfortable with.

## The shift that mattered most

The first month, I used AI the way everyone does: type a comment, accept the completion, move on. It felt fast. It was also buggy, inconsistent, and exhausting to review. I was spending more time reading generated code than writing it.

The real gain came when I stopped treating AI as a junior developer and started treating it as a very fast rubber duck that can also type. Concretely, that meant moving AI from "author" to "accelerator" in three specific places.

## 1. Boilerplate I already know how to write

I don't use AI to design architecture. I use it to write the code I could write in my sleep but would rather not.

Examples from a typical week:

- A FastAPI endpoint with Pydantic models, validation, and a standard error response shape. I write the signature and docstring; the model fills in the handler. ~4 minutes instead of 15.
- React components with TypeScript props, default values, and Storybook stories. I describe the props interface; it drafts the component. ~6 minutes instead of 25.
- SQL migrations: I give it the "before" and "after" schema description; it writes the `ALTER TABLE` statements and a rollback. ~3 minutes instead of 10.

Across a week, that's roughly 6-8 hours returned. Not from cleverness. From eliminating keystrokes I wasn't learning anything from.

## 2. Tests I wouldn't have written

This is where the leverage is largest. I'm honest that I skip tests when I'm tired or behind. AI made the marginal cost of a test low enough that I stopped skipping.

My pattern: implement the function, then prompt for tests covering the happy path, one boundary case, and one error case. I review every assertion. The model is bad at inventing the right edge cases, but it's good at writing the scaffolding once I name them.

Result: test coverage on my last three projects went from "aspirational" to genuinely enforced in CI. Bugs caught before merge went up about 40%. Bugs that slipped to production stayed flat, which tells me the tests are catching the boring failures, not the interesting ones.

## 3. Reading code I didn't write

This one surprised me. The highest-value use of AI in my day is paste-a-function-and-ask-what-it-does.

When I inherit a module, I used to spend an hour tracing imports and building a mental model. Now I paste it in, ask for a plain-English summary, ask what the invariants are, and ask what would break if I changed a specific line. Twenty minutes to a working mental model instead of sixty.

I'm not trusting the summary blindly. I'm using it as a map, then verifying the landmarks myself.

## The tools, specifically

- **Cursor** for in-editor work. The inline edit (`Cmd+K`) is the feature I use most; the chat panel is where I paste unfamiliar code.
- **Copilot** in VS Code when I'm on a machine where I can't install Cursor. Completion quality is slightly behind Cursor's, but good enough.
- **Claude** in the browser for architecture questions, large refactors, and anything requiring a long context window. I paste whole files, not snippets.
- **Aider** in the terminal for repo-wide changes where I want a diff I can review before applying. Good for renames and mechanical refactors.

I do not use any "autonomous agent" that edits files without me reviewing. I've tried three. Each time it made a change that compiled, passed tests, and was wrong in a way I only caught reading the diff. The review cost ate the savings.

## The honest limitation

Here's the trade-off I haven't resolved: my typing speed and recall of syntax have gotten slightly worse. Not dramatically. I notice it when AI is unavailable — on a plane, in a restricted environment, during an outage. I reach for completions that aren't there. I blank on a method name I used to know.

The cause is obvious: I offloaded repetition, and the repetition was also practice. I'm not sure this is a real problem. Muscle memory for `Array.prototype.reduce` is not the skill that makes me valuable. But I'd be dishonest if I said I hadn't noticed it, and I'd be dishonest if I said I had a fix. My current mitigation is one "manual day" per month where I disable completions entirely and write by hand. It's annoying and probably not enough.

## What didn't work

- Letting AI pick the architecture. It defaults to whatever pattern is most common in its training data, which is rarely what your system needs.
- Long prompts with ten requirements. It satisfies six well and silently drops four. Shorter, sequential prompts win.
- Asking for "best practices." Vague. Ask for a specific constraint instead: "no external dependencies," "O(n) in the size of the input," "must handle null."

## The bottom line

AI made me faster at the parts of programming that were never the point: typing, scaffolding, reading. It did not make me better at the parts that are: deciding what to build, knowing when a design is wrong, recognizing a bug by instinct. Those still require the same hours of thinking they always did.

If you're starting out: learn the craft first, then add the tools. If you're already senior: the tools are worth adopting, but measure your own output honestly rather than trusting the vibe.

The day I can't tell the difference between AI-written code and my own, I'll know I've stopped being useful. So far, I always can.
