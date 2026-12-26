# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend Friday afternoons writing unit tests for data transformers. Now I spend that time refactoring the transformers themselves. The difference is not because I became faster at typing. It is because I stopped treating every blank file as a cold start.

My setup is simple. I use GitHub Copilot for inline suggestions inside VS Code, Cursor when I need to refactor across multiple files at once, and Ollama running locally on my machine for any code I cannot send to a cloud API. I accept roughly one in three inline suggestions. The rest I reject or rewrite. I never commit AI-generated code without reading it first.

Here is the workflow I follow, and where it still falls short.

## 1. Explain legacy code before touching it

When I inherit a module I did not write, I paste the file into the chat and ask: "What does this function do, and where are the edge cases?" The AI usually identifies the happy path and flags obvious gaps, such as missing null checks or unhandled API error codes. I verify those claims against the actual logic, then write down the behavior in plain English before I change anything.

This step used to take me an hour of tracing variables by hand. Now it takes ten minutes, but I still treat the AI's explanation as a hypothesis, not documentation.

## 2. Generate test skeletons, not final assertions

I ask the AI to write test scaffolding for a specific function. For example: "Write Jest tests for this validation function. Cover valid input, empty strings, and strings longer than 255 characters."

The AI produces the `describe` and `it` blocks, but I write every assertion myself. I have caught too many cases where the AI-generated test passed for the wrong reason—checking that a function returns an object instead of checking that the object contains the right keys. The AI gives me structure; I provide the correctness.

## 3. Refactor across files in one pass

For larger changes, I open the folder in Cursor and ask it to extract a repeated pattern into a shared utility. If I have the same date-formatting logic in three services, I highlight all three files and request the extraction. The AI proposes the new file, updates the imports, and highlights the changed lines.

I review each file individually. A multi-file refactor that used to take two hours of careful find-and-replace now takes twenty minutes, but only because I am willing to revert the entire change if one import path breaks.

## 4. Draft commit messages and pull request descriptions

After I finish a feature, I paste the diff summary into the chat and ask for a conventional commit message and a short changelog entry. I edit the output heavily. The AI tends to be vague—"fix bug" or "update logic"—so I force it to include the specific file names and the behavioral change.

## The trade-off

The honest limitation is trust. AI-generated code looks confident, but it can fail on an edge case I did not think to test. I have merged subtle off-by-one errors because I trusted a suggestion too much and skipped a manual trace. I now treat every AI-generated block as code written by a junior developer who needs a thorough code review. The speed gain is real, but it comes with the cost of sustained vigilance. If you stop reviewing, the productivity boost turns into technical debt.
