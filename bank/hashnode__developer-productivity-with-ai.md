# Developer productivity with AI

# AI in My Editor: A Developer's Productivity Playbook

The first time I asked an AI to write a full database migration, it invented a column type that doesn't exist in PostgreSQL. I caught it during review, but the mistake cost me fifteen minutes of debugging. That experience taught me the rule I still follow: AI writes drafts; I write production code.

Here is how I use AI in my daily workflow, with the specific tools, steps, and numbers that actually show up in my work.

## 1. Scaffolding New Features

When I start a new API endpoint, I don't stare at a blank file anymore. I open my editor's AI autocomplete and give it a focused prompt:

> Generate an Express route handler for POST /orders. Use Joi for request validation, Prisma for the database write, and return a standardized JSON error response with status code 400 on validation failure.

The AI returns roughly twenty lines of boilerplate: imports, schema definition, route handler, try/catch block, and response formatting. I keep about 80 percent of it. I always rewrite the business logic inside the handler because the AI doesn't know my domain rules.

This cuts the scaffolding time for a standard endpoint from roughly 40 minutes down to about 10 minutes. Across five endpoints in a sprint, that's two and a half hours reclaimed.

## 2. Writing Tests

I treat test generation as a separate pass. After I finish a function, I paste it into a chat window and ask:

> Write Jest unit tests for this function. Include happy path, null input, empty array, and a case where the external API throws an error.

I usually get back eight to twelve test cases. Two or three are wrong or test behavior I didn't intend. The rest are usable after I adjust the mock data. I never copy-paste test suites without running them, but having a first draft means I spend ten minutes reviewing instead of forty minutes writing from scratch.

## 3. Explaining Legacy Code

When I inherit a module with no documentation, I feed a 100-line function to the AI and ask:

> What does this function do? List side effects and potential failure points.

The AI often spots a silent failure or a deprecated library call I missed. I verify its explanation against the actual code and the git history before I make changes. This step doesn't replace reading the code, but it narrows the search area from an entire file to three specific lines.

## 4. Commit Messages and Documentation

For the final cleanup, I use AI to draft commit messages and README sections. I paste the diff summary and ask for a conventional commit message. I edit the output to match my team's style. This saves about five minutes per pull request, which adds up over a week.

## My Tool Stack

I use three setups depending on the task:

- **Editor autocomplete** for line-by-line code generation while I type.
- **A chat interface** for multi-file refactors and test generation.
- **A terminal command** that sends a file to an AI model and returns a suggested diff, which I review before applying.

I don't pay for every tool. I stick to one editor integration and one chat account, which keeps the cost under twenty dollars per month.

## The Honest Limitation

AI writes code that looks correct but behaves subtly wrong. I have merged AI-generated functions that passed type checks but returned null in production because the AI assumed a field always existed. Because of this, I spend more time reading and reviewing AI output than I used to spend writing code from scratch. The net speed gain is real, but it comes with a higher review tax. If you skip the review, you will ship bugs faster.

## The Workflow I Follow

1. Prompt the AI for scaffolding with specific stack and constraints.
2.
