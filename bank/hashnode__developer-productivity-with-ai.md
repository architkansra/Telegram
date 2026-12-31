# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I keep a side-by-side setup: my editor on the left, an AI chat window on the right. When I start a new feature, I do not ask the AI to "build the feature." I ask it to write the first failing test, then I write the code to make it pass. This keeps me in the driver's seat and stops me from blindly accepting code I do not understand.

Here is the workflow I have settled into, with the tools and numbers I actually track.

## The tools in my rotation

- **GitHub Copilot** inside my editor for inline autocomplete.
- **Cursor** for refactoring across multiple files and for asking questions about my own codebase.
- **Claude** (via web chat) for architecture decisions, SQL schema design, and writing documentation drafts.

I do not use every tool for every task. I match the tool to the job so I am not context-switching constantly.

## How I use it day to day

### 1. Writing tests

Before I touch implementation code, I paste the function signature and requirements into the chat and ask for five test cases, including edge cases. The AI usually gives me a decent starting point, but I rewrite the assertions to match my actual domain logic. This step takes me about eight minutes instead of the forty-five minutes I used to spend staring at a blank test file.

### 2. Refactoring legacy functions

I had a 420-line function that handled user onboarding, email validation, and welcome-email dispatch all in one block. I copied it into Cursor and asked it to split the function into three smaller ones with clear inputs and outputs. The AI produced a reasonable skeleton, but it missed two error-handling branches. I restored those manually. The final refactor cut the function down to four files totaling 180 lines, and I can now unit-test each piece in isolation.

### 3. Debugging stack traces

When I hit an error I do not recognize, I paste the stack trace and the three most relevant source files into the chat. I ask for three likely causes, ranked by probability. The AI is right about half the time. When it is wrong, the wrong answers still point me toward parts of the code I had not considered, which shortens my search.

### 4. Writing SQL and boilerplate

I am not fluent in every dialect of SQL. I describe the query I need in plain English—"find all users who signed up in the last quarter but have not placed an order"—and the AI drafts the join. I always run the query against a staging database first. I have caught the AI using `BETWEEN` with timestamps in ways that exclude edge-case dates, so I treat every draft as a starting point, not a final query.

### 5. Documentation

I ask the AI to write a README section from my code comments, then I edit it heavily. The AI tends to over-explain obvious steps and under-explain the non-obvious ones, so I swap the emphasis around before publishing.

## What I track

I keep a simple running tally in a notes file. Over the last few months, I estimate that AI writes roughly 30 percent of the lines I commit. I rewrite or delete about half of what it suggests. My net gain is not in lines of code per hour; it is in time saved on blank-page syndrome and boilerplate. Tasks that used to take an hour now take twenty minutes, but only because I spend the other forty minutes reviewing and testing.

## The honest limitation

AI writes confident, plausible code that uses deprecated APIs or imports packages that do not exist in my project's lock file. I have merged suggestions that looked correct in the chat but failed in CI because the AI hallucinated a function signature. I now spend as
