# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

The first time I let an AI write a production database migration, I spent an hour fixing the rollback script. It looked correct at a glance. It passed my quick sanity check. Then I ran it against a staging copy of the real schema and watched it fail because the AI assumed a column existed that had been renamed six months earlier. That mistake taught me the rule I still follow: AI writes drafts. I write the contract.

I have been using coding assistants for about two years. My stack is simple: GitHub Copilot inside VS Code for inline completions, Cursor for larger refactors, and ChatGPT when I need to talk through architecture or decode an unfamiliar error log. I do not pay for every tool on the market. These three cover my daily workflow.

Here is the system I use, the numbers I track, and the one trade-off I accept.

## The Setup

I start every project with a rules file. In VS Code, that means a `.github/copilot-instructions.md` file. In Cursor, it is a `.cursorrules` file in the project root. I write three things in it:

1. The stack and versions I am using (language, framework, test runner).
2. The style rules I care about (no `any` in TypeScript, functions under 50 lines, named exports only).
3. The testing standard (every new public function gets a unit test).

This context stays under 200 words. I keep it short because long system prompts make the model lazy. It starts ignoring the details after the first paragraph.

When I open a file, I let the autocomplete run. I accept roughly 40 percent of inline suggestions. The rest I reject or rewrite. If I accept a suggestion, I immediately place my cursor at the end of the inserted block and read it aloud. That slows me down enough to catch hallucinated API calls.

## Prompt Patterns That Actually Work

I do not ask the AI to "build me a dashboard." That prompt is too vague and produces code I do not understand. Instead, I use narrow, repeatable patterns.

**Pattern 1: Test first.**  
Before I write a function, I prompt:  
`Write a failing unit test for a function that calculates monthly recurring revenue. It should handle null inputs, zero subscribers, and currency rounding to two decimal places.`

I run the test, watch it fail, then ask the AI to implement the function to make the test pass. This keeps the code honest.

**Pattern 2: Refactor by constraint.**  
When a file grows past 300 lines, I select the whole file and prompt:  
`Refactor this into three modules with the same public API. Do not change behavior. Keep error messages identical.`

A 420-line file usually becomes three files totaling about 180 lines. I run the existing test suite after every refactor. If a test breaks, I revert and try again with a tighter constraint.

**Pattern 3: Error translation.**  
When I hit a stack trace I do not recognize, I paste the error and the surrounding 30 lines of code into ChatGPT with this prompt:  
`Explain this error as if I am a senior engineer who has never used this library. List the three most likely causes in order of probability.`

I never copy-paste the suggested fix directly. I use the explanation to form a hypothesis, then test it locally.

## The Review Process

AI code looks confident. That is the danger. My review checklist is short and non-negotiable:

- **No secrets.** I never paste API keys, connection strings, or customer data into a chat window.
- **Run the linter.** If the suggestion introduces a lint error, I reject it immediately.
