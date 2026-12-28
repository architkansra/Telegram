# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I spent an afternoon staring at a Jest test suite that refused to pass. The component was a simple data table, but every mock I wrote collided with the real API shape. I opened a chat window, pasted the failing test and the component source, and asked for a fix. The AI suggested a mock that matched the actual response structure. The suite went green in two minutes.

That is the pattern I repeat now. AI does not replace my engineering judgment, but it removes the friction between knowing what to build and having it compile.

Here is the workflow I use, with the tools and numbers behind it.

## 1. Boilerplate and scaffolding

When I start a new feature, I rarely write the first twenty files by hand. I prompt GitHub Copilot or Cursor with a description of the endpoint, the database table, and the frontend shape I need.

Example prompt I reuse:

> Generate a Node.js Express route handler for POST /invoices. Validate the body with Zod. Insert into PostgreSQL using pg. Return 201 with the inserted row. Include error handling for duplicate invoice numbers.

The output is not production-ready, but it gives me the skeleton: route definition, validation schema, SQL query, and response shape. I then fill in the business logic. This cuts the time to scaffold a standard CRUD endpoint from roughly forty minutes to about eight.

## 2. Debugging stack traces

When a production error arrives, I copy the full stack trace and the surrounding function into a chat window. I ask for the three most likely causes and a fix for each.

I do not copy-paste the suggested fix directly. I use it as a hypothesis list. If the AI points to a null check on a response object, I verify whether that object can actually be null in my schema before I change the code. This usually narrows a thirty-minute investigation down to five minutes of reading logs and one line of actual change.

## 3. Writing tests I would otherwise skip

I am honest: I used to skip edge-case tests because writing them felt tedious. Now I feed the function to an AI model and ask it to generate test cases for invalid inputs, empty arrays, and concurrent calls.

I review each generated test, delete the ones that test implementation details instead of behavior, and keep the rest. In one recent refactor, this added thirty test cases to a module that previously had four. The regression count after deployment dropped to zero.

## 4. Explaining legacy code

Inherited codebases often contain functions with names like `processDataFinalV2`. I paste the function into a chat window and ask:

- What does this function do?
- What are the side effects?
- What would break if I removed the conditional on line 47?

The answers are starting points, not truth. I verify by reading the code and running the function in isolation with sample inputs. The AI saves me from reading the same block ten times; it does not replace reading it once carefully.

## 5. Refactoring with context

I use inline AI editing (for example, Cursor’s command palette or Copilot chat inside the editor) to extract methods, rename variables, or convert callbacks to async/await.

A repeatable step I follow:

1. Select the block.
2. Ask: "Refactor this to reduce nesting and extract the validation logic into a named function."
3. Read the diff.
4. Run the existing tests.
5. Commit only if tests pass and the diff is under fifty lines.

If the diff balloons or the AI introduces a library I did not ask for, I discard it and refactor manually.

## The trade-off

The honest limitation is that AI writes plausible code that fails at edge cases I did not think to test. It will invent method names, assume library versions
