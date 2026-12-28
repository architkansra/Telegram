# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I write software for a living, and AI tools sit inside my daily workflow the way a linter or a debugger does: useful, mechanical, and never the thing making the actual decisions. This is the setup I have settled on after a lot of trial and error, with concrete numbers where I can give them.

## My Daily Stack

Three tools cover almost everything:

- **GitHub Copilot** inside VS Code, inline completions only. I do not use the chat panel.
- **A browser-based model** (ChatGPT or Claude, depending on the task) for anything bigger than a function.
- **The terminal**, where I paste stack traces and ask "what is the most likely cause?"

That is it. I tried agent-style tools that edit files automatically, and they cost me more time than they saved because reviewing a 40-file diff is slower than writing the code.

## Where It Actually Saves Me Time

### CRUD scaffolding: about 75% faster

When I add a new resource to an Express + Prisma API, the shape is predictable: route, controller, service, repository, Zod schema, and a test file. I used to spend roughly 45 minutes on a standard endpoint. Now I paste the Prisma model into a chat window and ask:

> Generate the controller, service, and Zod schema for this model. Match the style of the attached `user.controller.ts`. Return only the new files, no explanation.

I get back something 90% correct in under a minute. The remaining 10% is fixing imports, renaming a method, and checking that the Zod schema matches my validation conventions. Total time: about 10 minutes.

The key is attaching a real file from my repo. Without that, the output drifts toward generic Express patterns that do not match my project.

### Unit tests: coverage from 40% to 85% in one sitting

Writing tests for utility functions is where AI earns its keep. I select a function, copy its signature and body, and prompt:

> Write Jest tests for this function. Cover the happy path, empty input, null, and one edge case you think I missed. Use my existing test style: `describe` blocks, `it` with "should" phrasing.

I rarely accept the tests verbatim. The model invents a case I did not think of about once in three prompts, and that alone is worth it. I still run them, and I still delete the weak ones.

### Debugging: faster hypothesis generation

When a stack trace is long and the error message is unhelpful, I paste the trace plus the relevant function and ask for three likely causes, ranked by probability. I am not asking it to fix the bug. I am asking it to narrow the search space. It is wrong often enough that I treat its answers as suggestions, not answers, but even being wrong usefully saves 20 minutes of staring.

### Refactoring: suggestions only, applied by hand

For renames across modules or extracting a repeated block, I ask the model to describe the change, not perform it. "Here are three files. What is the smallest refactor that removes the duplication?" Then I use my IDE's rename and extract features to do it. AI is bad at knowing which references are live, and I have been burned by silent breakage.

## Where I Do Not Use It

- **Architecture decisions.** It will happily design a microservices split for a problem that needs a single table column.
- **Security-sensitive code:** auth flows, token handling, anything touching permissions. I write these by hand and review them twice.
- **Performance hot paths.** It optimizes for readability, not cache behavior.
- **Anything I cannot verify.** If
