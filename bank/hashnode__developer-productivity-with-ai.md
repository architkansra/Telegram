# Developer productivity with AI

# AI in My Daily Developer Workflow: What Actually Saves Time

I used to spend forty minutes writing unit tests for a new API endpoint. Now I spend ten. The difference isn't magic; it's a repeatable process for handing off the right chunks of work to an AI coding assistant while keeping final approval in my own hands.

Here is the setup I use, the specific steps I follow, and the one trade-off I accept.

## The tools I keep open

I run three tools side by side during a normal workday:

- **GitHub Copilot** for inline completions in my editor
- **Cursor** for multi-file refactoring and chat-based exploration
- **Ollama** running a local code model when I need to paste proprietary logic I don't want leaving my machine

I do not use every tool for every task. Copilot handles the small stuff; Cursor handles structural changes; Ollama handles sensitive code.

## Step 1: Reduce autocomplete noise

Inline suggestions can break concentration if they fire constantly. I changed my editor setting so completions only appear after I stop typing for 300 milliseconds. That small delay cut my accidental tab-accepts by roughly half and forced me to read each suggestion before accepting it.

When I do accept a block, I read it line by line. AI-generated code often looks correct at a glance but imports a library I do not use or catches the wrong exception type.

## Step 2: Write boilerplate with a template, not a blank chat

For a new feature, I start with a prompt I save in a snippet manager:

```
Create a [framework] route handler for POST /[resource].
Requirements:
- Validate request body against this schema: [paste schema]
- Return 400 with field-specific errors on validation failure
- Call service layer function [name]
- Return 201 with the created resource ID
- Add JSDoc comments
```

Pasting the schema into the prompt matters. Without it, the AI invents field names and I spend more time fixing its assumptions than writing the code from scratch.

The output usually gives me 30 to 40 lines of usable code. I paste it into a new file, run the linter, and adjust variable names to match my project's conventions.

## Step 3: Refactor legacy functions in small bites

I do not ask the AI to refactor an entire 600-line file at once. The context window fills up, and the output starts dropping lines or hallucinating function signatures.

Instead, I isolate one function, copy it into the chat, and ask:

```
Extract the input validation from this function into a standalone function named validateInput.
Keep all existing error messages exactly the same.
Do not change the public API of the original function.
Return only the refactored code and a short diff summary.
```

I review the returned diff, run the existing tests for that module, and only then replace the original code. If the function has side effects, I write a failing test first, refactor, then confirm the test still fails in the expected way before I consider the refactor complete.

## Step 4: Generate tests after the feature works

I write the feature code first, then ask the AI to generate tests. This prevents the AI from designing my API for me based on test assumptions.

My standard test prompt:

```
Write unit tests for the function [name] in [file].
Cover these cases:
1. Valid input returns expected output
2. Missing required field returns error
3. Invalid data type returns error
4. Boundary value at minimum limit
5. Boundary value at maximum limit

Use [testing framework] and [mocking library if applicable].
```

The AI typically produces five to eight test cases. I run them, delete any that test behavior I do not actually want, and keep the rest.
