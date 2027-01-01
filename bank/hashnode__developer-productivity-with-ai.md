# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing My Mind

I was staring at a 400-line Python function that handled CSV imports, email validation, and database writes all in one block. It had no tests. My job was to add a new column to the import without breaking the existing pipeline.

I used to solve this by reading the function three times, sketching the data flow on paper, and carefully adding one conditional at a time. Now I start by pasting the function into a chat-based coding assistant and asking it to extract the email validation into a pure function with type hints. I review the output, run it against my test data, and only then merge it into the file.

This is my current workflow, broken down into the specific steps I actually repeat.

## 1. Boilerplate and scaffolding

When I start a new feature, I write a one-paragraph spec in a comment block and ask the AI to generate the initial structure. For a REST endpoint, that might look like:

```
Create a FastAPI route that accepts a JSON payload with user_id and amount,
validates that amount is positive, writes to a PostgreSQL table called
transactions, and returns a 201 with the new record ID.
```

The AI produces the route, the Pydantic model, and the SQL insert statement. I then spend ten minutes adjusting the connection string, adding my actual table schema, and writing the error handling. What used to take me forty-five minutes of copying from old projects now takes about twelve.

## 2. Refactoring legacy code

I treat AI as a pair programmer that never gets tired of reading the same messy function. I paste a long method and ask for specific extractions:

- "Split this into three functions: one to parse input, one to calculate the total, and one to format the response."
- "Add type annotations to every parameter and return value."
- "Replace the nested if-else blocks with a dictionary dispatch."

The key is to ask for one change at a time. If I request a full rewrite, the AI tends to invent variable names and logic that don’t match my codebase. Incremental refactoring keeps the diff small enough to review in a single screen.

## 3. Writing tests I would otherwise skip

I am honest with myself: I used to skip edge-case tests because writing them felt tedious. Now I feed the function to the AI and ask:

"Write pytest tests for this function covering the happy path, an empty input list, a list with negative numbers, and a None input."

I review each test, delete the ones that test obvious Python behavior, and keep the ones that catch real domain errors. I estimate this cuts my test-writing time by roughly half, and more importantly, it means I actually ship tests.

## 4. Regex, SQL, and shell commands

These are the tasks where I save the most time. Instead of remembering whether I need a non-capturing group or how to write a recursive CTE, I describe what I want:

- "Write a regex that matches ISO 8601 dates but rejects February 30th."
- "Write a PostgreSQL query that returns the top three customers by total spend in the last quarter, including customers with zero orders."

I paste the result into a scratch file, run it against sample data, and tweak until it works. I never copy regex or SQL directly into production without testing it first.

## 5. Explaining error messages

When I hit a stack trace I don’t recognize, I paste the last thirty lines into the chat window along with the relevant code snippet. The AI usually identifies the root cause faster than I would by searching through documentation. I treat the answer as a hint, not a solution, and verify it by reproducing the error locally before applying any fix.

## The honest limitation

AI writes code
