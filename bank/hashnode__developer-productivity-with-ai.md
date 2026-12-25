# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend forty minutes staring at a blank test file before writing a single assertion. Now I write the comment that describes what the function should do, let the editor suggest the implementation, and spend my time verifying edge cases instead of typing boilerplate. The shift did not happen because I found a magic prompt. It happened because I stopped treating the AI like a search engine and started treating it like a junior pair programmer who needs constant supervision.

Here is the workflow I use, with the tools and numbers that actually moved the needle for me.

## Start with intent, not syntax

Before I touch the keyboard, I write a plain-language comment describing the function's purpose and constraints. For example:

```python
# Parse a CSV upload, skip malformed rows, and return a list of
# dictionaries with keys: id, email, created_at
# Raise ValueError if the file is empty or missing required headers
```

I paste that into my editor's inline completion and let it generate the first draft. I do not copy-paste the result directly into the codebase. I read it line by line, rename variables to match my project's conventions, and delete anything that imports a library I do not use.

This step alone cut my boilerplate time from roughly forty minutes to about five minutes per function. The remaining thirty-five minutes go into verification, which is where the actual engineering happens.

## Let the AI write tests, but write the assertions yourself

I ask the AI to generate test scaffolding for the function I just wrote:

```
Write pytest fixtures and test cases for the parse_csv_upload function.
Include cases for empty files, missing headers, and malformed rows.
```

Then I rewrite the assertions myself. AI-generated tests often pass for the wrong reasons or assert implementation details instead of behavior. By writing the assertions, I force myself to understand what correctness looks like. If I cannot write the assertion, I do not understand the function well enough to ship it.

## Use AI for refactoring, not for architecture

When I have a working function that feels messy, I paste it into the chat and ask:

```
Refactor this function to reduce nesting and separate I/O from business logic.
Keep the public signature unchanged.
```

The AI usually suggests a cleaner structure. I apply the parts that fit my codebase and discard the rest. I never ask the AI to design a new module or choose a database schema. It does not know my deployment constraints, my team's on-call rotation, or the weird edge case that appeared in production last quarter. Architecture decisions stay with me; syntax cleanup goes to the AI.

## Debugging with stack traces, not guesses

When an exception hits, I paste the full stack trace and the relevant source file into the chat:

```
This endpoint returns a 500 when the payload contains nested JSON.
Here is the traceback and the handler code. Suggest three likely causes
and one fix for each.
```

The AI often spots a missing null check or an incorrect exception type that I overlooked because I was reading the same code for the tenth time. I treat its suggestions as hypotheses, not fixes. I reproduce the issue locally before applying any change.

## My tool stack

I use an editor with inline AI completion for daily coding, a separate chat window for refactoring and debugging, and a local LLM for sensitive code that cannot leave my machine. The specific products matter less than the boundary I keep between generation and review. If the tool can read my codebase and suggest edits inside the editor, I use it for boilerplate. If it cannot, I paste carefully and never include secrets, API keys, or customer data.

## The honest limitation

AI writes code that looks correct but fails in production because it does not know your data. It will suggest a database query that works on a sample schema but locks your
