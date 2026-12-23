# Developer productivity with AI

# How I Actually Use AI to Stay Productive as a Developer

I do not treat AI as a developer. I treat it as a very fast junior collaborator that never gets tired, never gets offended by blunt feedback, and occasionally invents APIs that do not exist.

That distinction matters. My productivity gains come from using AI for mechanical and repetitive work while keeping architecture, trade-offs, and final review in my own hands.

## The Workflow I Use on Most Tasks

For a typical feature, I follow the same loop.

### 1. Write the constraint before asking for code

Before I ask for implementation, I write a short specification in plain text:

- Input and output types
- Error cases
- Performance limits
- Compatibility constraints
- What must not change

This takes about 5 minutes and saves much more later. AI is good at filling in details, but it is bad at guessing which details matter.

### 2. Ask for a plan, not code

I usually start with something like:

> Given this function signature and these constraints, propose three implementation approaches. Include trade-offs. Do not write code yet.

I pick one approach, sometimes combine two, and only then ask for code. This prevents the “looks right, but doesn't fit the system” problem.

### 3. Generate small pieces

I rarely ask for a full feature in one prompt. I ask for one function, one test file, one migration, or one refactor at a time.

A good batch size is usually 30 to 80 lines of code. Anything larger becomes hard to review properly, and review is where the real cost hides.

### 4. Run tests immediately

Every generated block goes through the same gates:

- Type check
- Lint
- Unit tests
- Manual edge-case test

If a generated function passes tests but I cannot explain why it works, I slow down and rewrite the confusing part myself.

## Where AI Saves the Most Time

### Boilerplate and glue code

CRUD endpoints, DTO mapping, validation schemas, and test setup are where AI shines. I can often reduce a 90-minute task to 25 minutes by generating the repetitive parts and focusing my time on behavior.

### Exploring unfamiliar code

When I inherit a codebase, I ask AI to explain a module in terms of data flow, side effects, and entry points. This is faster than grepping blindly, especially when the naming is inconsistent.

### Test scaffolding

AI is useful for generating the first draft of tests, especially table-driven cases. I still decide which edge cases matter and remove tests that assert implementation details instead of behavior.

### Refactoring hints

For a large refactor, I ask AI to identify duplicated patterns and suggest extraction points. I do not accept its refactor blindly, but it helps me see duplication I might miss after staring at the same code for hours.

## A Concrete Example

Suppose I need to add retry logic to an HTTP client.

I do not ask:

> Add retry logic to this client.

I ask:

> Add retry logic to this function. Constraints: max 3 attempts, exponential backoff starting at 100ms, retry only on 5xx and network errors, never retry on 4xx, preserve the original error, and keep the public API unchanged. Show the diff only.

Then I review:

- Are retries applied to the right error types?
- Is the delay capped?
- Is cancellation respected?
- Does logging avoid leaking sensitive headers?
- Are tests covering timeout behavior?

That prompt is longer, but it turns a vague request into a reviewable change.

## Rules I Follow to Avoid Losing Time

1. Never paste secrets, tokens, or customer data into a prompt.
2. Never accept generated code without reading every line.
3. Never let AI choose the architecture for a critical path.
4. Prefer small diffs over impressive demos.
5. If the AI is confidently wrong twice, stop prompting and write it myself.

The last rule matters more than it sounds. There is a point where continuing to prompt becomes slower than coding.

## The Honest Limitation

The biggest trade-off is not accuracy. It is understanding debt.

AI can produce code that passes tests today but is slightly harder for a human to maintain tomorrow. A function generated in 20 seconds may take 20 minutes to understand during an incident six months later. If I accept too much code I did not reason through, I am borrowing time from my future self.

My compromise is simple: AI writes the first draft of mechanical code, but I own the explanation. If I cannot explain a generated block to another developer in plain language, it does not merge. That one rule has kept the speed without letting the codebase become mysterious.
