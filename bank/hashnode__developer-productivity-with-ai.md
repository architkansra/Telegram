# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I've been writing software for about twelve years. About two years ago I started using AI tools daily — not as a novelty, but as a genuine part of my workflow. Some of what I tried was useless. Some of it changed how I work permanently. This is the stuff that stuck.

## The Rule I Wish I'd Learned Earlier

AI is a fast junior developer who has read every textbook but has never debugged a production incident at 2 AM. That framing shapes everything.

When I treat it as a collaborator whose work I must review, it's incredible. When I treat it as an oracle that produces finished code, I waste hours cleaning up subtle bugs that were harder to find than if I'd written the code myself.

The mental shift: I am still the engineer. The AI is a tool that reduces friction on mechanical tasks. It does not reduce my responsibility for correctness.

## Where It Actually Saves Me Time

### 1. Boilerplate I've Written a Hundred Times

CRUD endpoints. Validation schemas. Docker compose files. Test fixtures. I used to spend real hours on this stuff. Now I prompt for it, scan the output, and move on.

My typical prompt looks like this:

```
Generate a FastAPI endpoint for creating a user.
- Fields: email (unique), password (min 8 chars), display_name
- Validate with Pydantic
- Return 201 on success, 409 if email exists
- Include a pytest test for the happy path and the duplicate-email case
```

That prompt takes me 30 seconds to write. The output usually needs 2-3 minutes of edits. Total: under 5 minutes for something that used to take 25.

**Important detail:** I always specify the framework, the expected status codes, and the test cases in the prompt. Vague prompts produce vague code. Specific prompts produce code I can almost paste directly.

### 2. Explaining Unfamiliar Code

When I land in a new codebase — a dependency, a legacy module, someone else's PR — I paste the code and ask for a walkthrough. Not "what does this do" but "walk me through the control flow, what are the edge cases, and what assumptions does this make about its inputs."

This is where AI genuinely shines. It's read millions of codebases and can map patterns I haven't seen before. I still verify everything, but my ramp-up time on unfamiliar code dropped from roughly a day to a couple of hours.

### 3. Writing Tests I Keep Procrastinating On

I'm honest about this: I used to skip tests for "simple" functions. Then a simple function broke in production and I spent a weekend fixing it.

Now I paste a function and prompt: "Write pytest tests covering: null input, empty string, unicode, and the boundary values [0, 1, -1]." I get a test file in 10 seconds. I review it, add the cases the AI missed (it usually misses one or two), and commit.

My test coverage went from ~60% to ~85% without adding hours to my week. That's not a small thing.

### 4. The "I Know What I Want But Not the Syntax" Moments

Regex. Date formatting. CSS flexbox properties. SQL window functions. These are the things I have to look up every time because the syntax is dense and I use each one just rarely enough to forget.

AI is a faster Stack Overflow for these. I ask in plain English, get an answer, verify it against the docs, and move on. This probably saves me 15-20 minutes a day, which compounds to over an hour a week.

## Where It Wastes My Time

I want to be honest about this because the hype skips it.

### The "Looks Right But Isn't" Problem

AI generates code that *looks* correct. Proper indentation, reasonable variable names, plausible logic. But it hallucinates APIs that don't exist, uses deprecated parameters, or subtly mishandles edge cases.

I've had it confidently generate a function call using a parameter that was removed two major versions ago. The code compiled. The tests passed. It failed in production because the parameter was silently ignored.

**My fix:** I run every AI-generated code block through the same review I'd give a junior dev's PR. Lint it. Type-check it. Read it line by line. If I can't explain what every line does, I don't merge it.

### Over-Engineering

Left unchecked, AI will generate a 200-line solution with abstract base classes, factory patterns, and dependency injection for a problem that needed 15 lines. It optimizes for "looks professional" rather than "is appropriate for the context."

I now add constraints to my prompts: "Keep this under 30 lines. No abstractions. Just solve the problem." That helps, but I still end up deleting code more often than I'd like.

## My Actual Workflow (Numbers Included)

Here's what a typical feature looks like for me now:

1. **Design** (10 min, no AI): I think through the data model and API shape myself. AI is bad at this because it doesn't know my system's constraints.
2. **Scaffold** (5 min, AI): Generate the endpoint, schema, and test stubs.
3. **Review scaffold** (5 min, me): Read every line. Fix the 2-3 things that are wrong.
4. **Business logic** (20-40 min, mostly me): This is where I actually code. AI helps with syntax, not decisions.
5. **Tests** (10 min, AI-assisted): Generate tests, review, add edge cases.
6. **Refactor** (5 min, me): Clean up what the AI bloated.

Total for a medium feature: about 90 minutes. Before AI: roughly 2-2.5 hours. That's a real, measurable improvement. Not 10x. About 30-40% faster.

Anyone claiming 10x productivity from AI is either doing trivial work or counting time they didn't actually save.

## Tools I Actually Use

- **Cursor** for in-editor AI (the diff view is genuinely useful for reviewing changes)
- **Claude** for complex reasoning tasks and architecture discussions
- **Copilot** for inline autocomplete on repetitive patterns
- **ChatGPT** for quick "how do I do X in Y" questions

I don't use all four every day. Cursor and Claude cover 90% of my needs. The others fill specific gaps.

## The One Honest Trade-Off

Here's the thing nobody talks about: my code is more uniform now. AI generates code in a certain style, and over time my codebase starts to look like AI wrote it. The idiosyncratic choices that made my code *mine* — my naming
