# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing the Craft)

My commit history tells a simple story: I write about 30% more code per week than before I started using AI assistants, and my PR cycle time dropped from roughly six hours to four for a typical feature. Those numbers are real, but they hide the part most articles skip — the places where AI quietly made me slower, and the one rule I now follow to keep that from happening.

## The stack I actually use

I keep this intentionally small. Four tools, each with one job.

- **GitHub Copilot** in VS Code for inline completion while I type.
- **Cursor** when I need edits across multiple files at once.
- **Claude** in a browser tab for design questions, API trade-offs, and refactoring plans I want to think through out loud.
- **Ollama with a local 8B model** for anything touching proprietary code or internal APIs I cannot send to a cloud endpoint.

That last one matters more than people admit. I have a shell alias that runs the local model against a pasted snippet, and I use it roughly a third of the time. The completions are worse than the cloud models, but the cost of leaking a client's schema is not worth the speed.

## Where AI genuinely saves me time

**Boilerplate and scaffolding.** A new CRUD endpoint with validation, serialization, and tests used to take me 45 minutes of mechanical typing. With Copilot filling the repetitive parts, it takes about 12. I measured this across 30 endpoints in one service, and the ratio held.

**Test generation.** I write the function signature and a one-line docstring, then ask for tests. The generated tests are rarely perfect, but they surface edge cases I would have missed — null inputs, empty arrays, boundary values. I keep roughly 60% of what gets generated and rewrite the rest.

**Refactoring moves.** Renaming across a module, extracting a helper, converting a callback to async/await. Cursor's multi-file edit handles these in one pass instead of a dozen find-and-replace operations.

## Where it has cost me time

Hallucinated APIs. This is the one that bites hardest. An assistant once suggested a method on a third-party library that did not exist. I spent 20 minutes reading documentation before realizing the method was fictional. Now I treat every suggested API call as untrusted until the type checker or a test confirms it.

Over-eager completions are the second problem. Copilot will happily finish a block in a style I did not choose, using a pattern I would not have written. Accepting those without reading is how codebases accumulate inconsistent conventions. I now read every completion in full before pressing Tab, and I reject about one in four.

## The honest trade-off

Speed versus understanding. When I accept completions without reading them, I ship faster and understand less. Two weeks later, debugging that same code takes longer because I never built a mental model of it. I tracked this: features where I accepted AI code blindly had 1.4x more follow-up commits for fixes.

## The rule I follow now

I never merge AI-generated code I cannot explain out loud. Before opening a PR, I read the diff line by line and narrate what each change does. If I hit a line I cannot explain, I rewrite that section
