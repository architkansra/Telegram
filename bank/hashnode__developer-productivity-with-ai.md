# Developer productivity with AI

# How I Cut My Coding Time in Half with AI — Without Trusting It Blindly

I have been shipping software for over a decade, and for most of that time my productivity curve looked like a plateau. I typed faster, learned better frameworks, and still spent the same exhausting hours on boilerplate, tests, and refactoring. The change came when I stopped treating AI tools as oracles and started treating them as extremely fast, slightly careless junior developers. That mental shift is what actually moved the needle.

## The Setup I Actually Use

I run three tools in parallel, each with a narrow job:

- **GitHub Copilot** inside VS Code for inline completions while I type.
- **Claude** for reasoning through architecture and writing multi-file refactors.
- **ChatGPT** for quick explanations of unfamiliar APIs and generating test scaffolding.

I do not pay for all three at once forever. I rotate based on the task. Copilot is always on. Claude is for anything touching more than two files. ChatGPT is for "explain this error in plain English."

## Where the Time Actually Disappears

Before AI, my typical feature took roughly 12 hours end to end: 3 hours of boilerplate, 4 hours of logic, 2 hours of tests, 2 hours of debugging, 1 hour of review prep. After integrating AI deliberately, that same feature takes about 6 hours. The breakdown now looks like this:

- Boilerplate: 45 minutes (down from 3 hours)
- Logic: 2.5 hours (AI drafts, I correct)
- Tests: 45 minutes (AI generates, I verify edge cases)
- Debugging: 1 hour (unchanged — AI often introduces subtle bugs)
- Review prep: 30 minutes

That is 6 hours saved per feature. Across a two-week sprint with six features, that is roughly 36 hours recovered. I do not use those hours to ship more features. I use them to review code more carefully, write better documentation, and actually sleep.

## The Workflow That Made It Work

### 1. Prompt with Constraints, Not Vibes

Bad prompt: "Write a function to parse CSV."

Good prompt: "Write a Python function parse_csv(path) that returns a list of dicts using csv.DictReader, skips blank lines, raises FileNotFoundError with a clear message, and includes type hints. No external dependencies."

The second prompt takes 20 seconds longer to write and saves 10 minutes of cleanup.

### 2. Always Diff Before Accepting

I never hit tab on a Copilot suggestion without reading the diff mentally. AI loves to rename variables mid-stream, drop error handling, or silently change return types. I treat every suggestion as guilty until proven innocent.

### 3. Generate Tests Last, Not First

I used to ask AI to write tests before implementation. That produced tests that matched the AI's assumptions, not my intent. Now I implement first, then ask for tests covering specific edge cases: "Write pytest tests for parse_csv covering missing file, empty file, quoted commas, and BOM encoding."

### 4. Use AI for the Boring Middle, Not the Interesting Edges

AI is excellent at: CRUD endpoints, mapping between DTOs, regex, config files, and docstrings. AI is poor at: concurrency logic, security-sensitive code, performance-critical loops, and anything involving money. I route accordingly.

## The Honest Limitation

Here is the trade-off nobody advertises: AI makes you faster at producing code, but it does not make you faster at understanding code. When something breaks in production at 2 AM, the AI is not on call. You are. I have shipped bugs that looked correct in review because the diff was clean and the tests passed — but the underlying logic was subtly wrong in a way the AI confidently asserted was fine.

My rule now: if I cannot explain every line of an AI-generated function to a colleague, I rewrite it by hand. That single rule has prevented three incidents I can count.

## The Numbers That Matter

- Average PR size dropped from ~400 lines to ~180 lines because AI helps me refactor incrementally.
- Review feedback rounds dropped from 2.3 to 1.1 per PR.
- My own rework rate (commits after PR open) stayed flat. AI did not reduce rework; it shifted it earlier, where it is cheaper.

## Closing Thought

Developer productivity with AI is not about typing less. It is about thinking more while typing less. The developers who win are the ones who keep their judgment sharp while delegating the mechanical parts. Treat the tool like a fast but unreliable teammate, review its work like a skeptical senior engineer, and you will feel the difference within a single sprint.
