# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend forty minutes writing the boilerplate for a new API endpoint. Now I spend ten. The difference is not because I type faster. It is because I stopped writing the first draft myself.

Here is how I integrate AI into my daily development work, the tools I rely on, and where I still slow down on purpose.

## My stack

I use three tools in rotation:

- **GitHub Copilot** for inline autocomplete inside my editor.
- **Cursor** for multi-file refactoring and context-aware edits.
- **ChatGPT** for architecture, database schema design, and generating edge cases.

I do not pay for every AI tool on the market. These three cover my workflow, and switching between them costs less than the time I would lose learning a new interface every month.

## Step 1: Turn requirements into a spec

Before I open my editor, I paste the product requirements into ChatGPT and ask it to list edge cases, missing states, and suggested database tables. For a recent billing module, this took twenty minutes. Doing the same analysis manually usually took me two hours, mostly because I kept forgetting to account for prorated upgrades and failed payment retries.

The output is never perfect. I treat it as a first draft that I correct before writing a single line of implementation code.

## Step 2: Scaffold with autocomplete

Once I have the spec, I start writing the entry point—usually a controller or route handler—and let Copilot suggest the surrounding structure. For a user registration flow, it generated the request validation, service call, and response mapper in about eight keystrokes. I reviewed every line, changed the error-handling format to match our existing patterns, and moved on.

This step saves me roughly thirty minutes per endpoint. The time saving compounds across a feature with six or seven endpoints.

## Step 3: Refactor across files

When I need to rename a domain concept—for example, changing `customer` to `account` across models, services, and frontend components—I use Cursor’s multi-file edit feature. On a recent refactor touching fourteen files, it completed the rename in eighteen minutes. Manually, that same task would have taken two hours and likely introduced at least one broken import.

I still run the full test suite afterward. AI is good at pattern matching, but it does not know about implicit dependencies in my codebase until I show them to it.

## Step 4: Generate tests, then break them

I write the happy-path tests myself, then ask ChatGPT to generate adversarial cases for the same function. For a payment calculator, it produced forty-seven test cases in three minutes, including negative amounts, expired cards, and concurrent transactions. I deleted the duplicates, fixed the ones that referenced nonexistent API endpoints, and kept the rest.

This step changed my testing ratio. I used to write tests after implementation. Now I write a skeleton, generate cases, implement to pass them, and refactor.

## Step 5: Debug with context

When I hit a stack trace I do not recognize, I paste the trace and the relevant two hundred lines of code into ChatGPT. It usually identifies the root cause in ninety seconds. The last time this happened, it spotted a missing null check on a third-party webhook payload that I had skimmed over three times.

I never paste authentication tokens, connection strings, or customer data into the chat window. That rule is non-negotiable.

## The trade-off

The honest limitation is review overhead. AI writes plausible-looking code quickly, but I spend more time reviewing it than I used to spend writing it from scratch. A subtle bug in an AI-suggested authentication middleware once made it to staging because I assumed the pattern was correct. Now I treat every AI suggestion as untrusted code until it passes my
