# Developer productivity with AI

# How I Use AI to Ship Code Faster

I used to spend afternoons writing boilerplate CRUD endpoints by hand. Now I let an AI draft the first version, then I review, test, and ship it. The code still bears my name, but the first draft rarely does.

Here is the workflow I actually use, with the tools, numbers, and trade-offs that come with it.

## The tools in my rotation

I do not rely on a single plugin. I switch based on the task:

- **Inline completion:** GitHub Copilot inside VS Code. It suggests the next ten lines as I type a function signature or a SQL query.
- **Chat-based refactoring:** Cursor or the Copilot Chat panel. I highlight a messy block and ask it to extract a method, add types, or convert callbacks to async/await.
- **Architecture and regex:** Claude or ChatGPT in a browser tab. I paste an API description and ask for a data model, or I paste a gnarly log format and ask for a regular expression.

## My step-by-step process

When I start a new feature, I follow this order:

1. **Write a comment first.** Before I touch implementation, I write a plain-language comment describing what the function should do, what it returns, and what errors it should handle.
2. **Generate a draft.** I trigger the AI completion and accept the suggestion that looks closest to correct.
3. **Read every line.** I do not paste AI output directly into a commit. I read it as if a junior teammate wrote it, checking variable names, imports, and edge cases.
4. **Write the test first or alongside.** I ask the AI to generate unit tests for the function it just wrote, then I run them. If a test fails, I fix the code, not the test.
5. **Refactor manually.** AI tends to produce nested conditionals and duplicated blocks. I clean those up before merging.

## What the numbers look like

A standard registration endpoint with validation, password hashing, and database insertion used to take me about two hours from empty file to passing tests. With AI drafting the boilerplate and test stubs, the same task takes me roughly forty minutes. That is not because I type faster; it is because I spend less time staring at a blank file and more time reviewing logic.

I estimate that about 60 percent of my test files now start as AI-generated drafts. I still write the complex integration scenarios by hand, but the repetitive happy-path cases are faster to generate and review than to type from scratch.

## The honest limitation

AI confidently invents method names and library functions that do not exist. I have seen it suggest a `.validateSync()` method on a schema object that only has `.validate()`. It will also import packages that are not installed in the project. Because of that, I never treat AI output as authoritative. I keep the official documentation open in a second tab, and I never merge AI-written code without running the full test suite first. The time I save on drafting is partially spent verifying that the code actually calls real APIs.

## How to start

Pick one repetitive task in your current project—writing test fixtures, generating SQL migrations, or converting JSON responses to TypeScript interfaces. Let an AI write the first version, then review it line by line. Measure how long the task takes with and without the draft. If the review takes longer than writing it yourself, adjust your prompt or keep doing it manually. The goal is shipping reliable code, not generating the most lines.
