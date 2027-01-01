# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend mornings writing the same boilerplate: repository interfaces, DTO mappings, and the standard set of unit tests that verify nothing interesting. Now I start with a prompt and end with a diff I review line by line. AI did not replace my judgment; it moved the tedious parts to the background so I can focus on architecture and edge cases.

Here is the workflow I actually run, the tools I pay for, and the one trade-off I refuse to ignore.

## The setup

I use three tools depending on the sensitivity of the code:

- **GitHub Copilot** for inline completions in public or open-source repositories. It sits in the editor and suggests the next block as I type.
- **Cursor** for refactoring across multiple files. It indexes the whole project, so I can ask it to rename a service everywhere or extract a shared component without hunting through folders.
- **Ollama** running a local code model when I work on proprietary or client code. Nothing leaves my machine, and the latency is acceptable for small completions.

I keep my editor configuration in a dotfiles repository so the same extensions, keybindings, and model endpoints load on any machine.

## Step 1: Generate the scaffolding, not the logic

When I start a new feature, I write a failing test first. Then I ask the AI to implement the interface that makes the test pass.

Example prompt I reuse:

```
Implement the UserRepository interface in src/repositories/user.ts.
Use Prisma as the ORM. Return a Result type with success and error variants.
Follow the existing error-handling pattern in src/repositories/base.ts.
```

The model usually returns 40 to 60 lines of code. I accept maybe one in three suggestions verbatim. The rest I edit because the AI tends to pick the most common library version, not necessarily the one pinned in my `package.json`.

I never copy-paste AI output directly into a feature branch. I paste it into a scratch file, run the type checker, and move it over only after the tests pass.

## Step 2: Refactor with context, not search and replace

When a function grows past 50 lines, I select the block and ask the editor’s AI panel to:

1. Extract the nested conditionals into guard clauses.
2. Rename ambiguous parameters to match the domain language.
3. Add JSDoc comments for public methods.

The key difference from manual refactoring is context. Because the tool can see related files, it does not suggest a variable name that collides with a helper in another module. I still run the linter and the full test suite afterward. AI refactoring is fast, but it is not refactoring-safe by default.

## Step 3: Debug stack traces, not guesses

When an exception hits production, I copy the stack trace and the relevant controller code into the chat window. I ask:

```
Here is the error and the handler that produced it. List three likely causes
and suggest a defensive check for each one.
```

The model usually catches things like a missing null check or an unhandled Promise rejection. It sometimes hallucinates a method that does not exist in the framework version I use, so I verify every suggestion against the documentation before applying it.

## Step 4: Write documentation last

I generate README sections and API docstrings from the code itself. I prompt:

```
Generate a Markdown table of the environment variables required by this service,
including default values and whether each is required or optional.
```

This saves me from maintaining a separate document that drifts out of sync. I review the output for accuracy, then commit it alongside the code.

## The honest limitation

AI writes plausible code faster than I can read it. That is the trap. If I accept suggestions
