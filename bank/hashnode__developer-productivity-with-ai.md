# Developer productivity with AI

# How I Use AI to Ship More Code Without Losing My Mind

I have been writing software for over a decade, and for the last couple of years AI has been part of my daily toolkit. Not as a magic button, but as a very fast, occasionally wrong junior developer sitting next to me. This is what actually stuck.

## The honest starting point

I did not get a 10x boost. Anyone promising that is selling something. What I got was roughly a 30 to 40 percent reduction in time spent on the boring parts of the job: scaffolding, repetitive tests, boilerplate CRUD, and first drafts of documentation. The interesting parts, architecture and debugging subtle state bugs, still take the same time they always did. Sometimes longer, because I have to verify what the assistant produced.

## Where AI earns its keep

Three places, consistently.

**1. Scaffolding and glue code.** When I start a new endpoint or a new React component with a form, the shape is predictable. I write a one-line comment describing the contract and let the assistant fill the rest.

```ts
// POST /users/:id/verify-email
// body: { token: string }, response: { verified: boolean }
// uses existing userService and emailService
```

I get a handler skeleton in about two seconds. I then spend thirty seconds fixing the import paths and the error handling. Net win: five minutes per endpoint.

**2. Tests I would otherwise skip.** I am honest about this. Without AI I wrote fewer tests than I should have. Now I paste a function and ask for edge cases, specifically boundary values and null inputs. I do not trust the generated tests blindly. I run them, watch them fail, and check whether the failure is in my code or in the test. Roughly one in five generated tests asserts something wrong, usually an invented contract. Still, having 80 percent of a test suite appear in seconds changes my behavior for the better.

**3. Explaining unfamiliar code.** I keep a habit of asking the assistant to summarize a file I did not write before I touch it. "What does this function assume about its inputs?" is a question it answers well and cheaply. It saves me from reading 400 lines to find the three that matter.

## The prompt habits that mattered

Vague prompts produce vague code. These patterns worked for me:

- State the contract first, then the implementation. Input, output, side effects, failure mode.
- Name the framework and version. "React 18, TypeScript strict, no external state library" beats "React".
- Ask for one thing at a time. A prompt that says "add validation, loading state, error toast, and tests" gets a bloated answer. Four separate prompts get four reviewable pieces.
- Include a snippet of existing code for style matching. The assistant copies your conventions when you show them, and invents its own when you do not.

I keep a small text file of prompts that worked and reuse them. That file is worth more than any new tool.

## The tools I actually use

I have tried most of them. My daily setup:

- GitHub Copilot inside VS Code for inline completion during typing. Best for small, local edits.
- Claude or ChatGPT in a browser tab for larger reasoning tasks: refactoring plans, test generation, explaining logs.
- Cursor when I want the model to operate across multiple files, which inline tools cannot do well.

I do not use AI for anything touching money, auth, or data deletion without reading every line. That is the rule.

## Measuring whether it is worth it

I tracked my own time for a month on a mid-size feature. Without AI: about 22 hours from branch to merged PR. With AI in my normal flow: about 15 hours. The saving came almost entirely from tests, scaffolding, and documentation. The review and debug time was identical. So the real gain is roughly one third of implementation time, not the whole task.

Your number will differ. Measure two or three features before claiming a win.

## The trade-off nobody mentions

The cost is cognitive. When I accept generated code too quickly, I lose my mental model of the codebase. Two weeks later I cannot explain why a function is shaped the way it is, because I did not shape it. That is a real liability during incidents.

My countermeasure is simple: if I cannot explain a block in one sentence, I rewrite it by hand before merging. That rule has saved me more than once.

## Closing

AI is a multiplier on whatever you already are. If you write careful code, it helps you write more of it. If you write sloppy code, it helps you write more slop, faster. The tool is not the differentiator. The review habit is.
