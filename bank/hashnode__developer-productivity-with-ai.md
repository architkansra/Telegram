# Developer productivity with AI

# How I Use AI to Ship Code Faster

I used to spend hours writing the same boilerplate: repository classes, DTO mappings, and repetitive unit tests. The work was necessary, but it left little energy for the parts of engineering I actually enjoy—designing systems and solving hard problems. About a year ago, I started integrating AI directly into my editor and terminal instead of treating it as a separate chat window. The change was gradual, but the output was measurable.

Here is the workflow I use, the tools I rely on, and the one trade-off I still have to manage.

## The tools in my daily stack

I do not switch between ten different AI products. I use three, and I keep them in specific lanes:

- **GitHub Copilot** inside VS Code for inline autocomplete and chat-based explanations.
- **Cursor** for multi-file refactoring and codebase-wide search-and-replace.
- **Claude** (via web interface) for architecture decisions, error-log analysis, and writing test suites from scratch.

I also keep **ripgrep** and **jq** in my terminal. AI writes the queries; I run them locally to verify results before I touch production code.

## Workflow 1: Scaffolding new features

When I start a new module, I prompt Copilot Chat with the exact contract I need, not a vague request.

Example prompt:
```
Generate a FastAPI endpoint at /orders that accepts a JSON body with customer_id and items, validates that items is a non-empty list, and returns a 201 with the created order ID. Use Pydantic v2 models. Include a repository dependency injected via Depends.
```

The AI returns about 60 lines of code. I paste it into a new file, then I:
1. Run the linter (`ruff check`).
2. Run the endpoint against a local Postgres container.
3. Delete any imports the AI invented.

This cuts the time from blank file to working endpoint from roughly 45 minutes down to about 8 minutes for me. The AI writes the skeleton; I supply the business rules and security checks.

## Workflow 2: Refactoring legacy code

I avoid asking AI to "refactor this file" without context. That usually produces code that compiles but breaks behavior in subtle ways.

Instead, I select a single function and ask Cursor to explain it first:
```
Explain what this function does, list every side effect, and identify any edge cases that are not handled.
```

Once I understand the code, I ask for a refactor with constraints:
```
Extract the validation logic into a pure function named validate_order_input. Do not change the public signature of process_order. Keep all existing error messages identical.
```

After the edit, I run the existing test suite. If coverage is thin, I write a failing test first, then let the AI suggest an implementation, then I verify it manually.

## Workflow 3: Writing tests

Tests are where I see the biggest productivity gain. I used to skip edge cases because writing them by hand felt tedious. Now I paste the function source into Claude and ask:

```
Write pytest tests for this function. Cover the happy path, empty input, null input, and one invalid-type case. Use fixtures where appropriate.
```

The AI generates 30–40 lines of test code in seconds. I review each test, adjust the assertions to match my domain logic, and run them. On one recent module, test coverage moved from roughly 30 percent to 65 percent without adding a full day of manual work.

## Workflow 4: Debugging production errors

When an exception appears in logs, I copy the stack trace and the surrounding 50 lines of source into Claude:

```
Here is a stack trace and the relevant source code. List the three most likely root causes, and for each, suggest
