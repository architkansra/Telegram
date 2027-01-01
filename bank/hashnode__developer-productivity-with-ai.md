# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend mornings writing boilerplate before the real work began. Setup files, repetitive CRUD endpoints, and test scaffolding ate up time that should have gone to architecture and edge cases. I started integrating AI into my editor not as a replacement for thinking, but as a way to remove the friction between an idea and working code.

Here is the system I actually use, with the tools, numbers, and trade-offs I have lived with.

## My Daily Stack

I keep three tools in regular rotation:

- **GitHub Copilot** for inline completions while I type inside a single file.
- **Cursor** for multi-file refactoring and large-scale renames across a project.
- **Ollama** running a local code model when I need to paste proprietary logic into a prompt without sending it to a cloud API.

I do not use more than this. Adding every new extension creates more context switching than it saves.

## How I Actually Work

**Step 1: Write the failing test first.**  
I write a test that describes the behavior I want, then run it to confirm it fails. Only then do I open the AI chat panel and paste the test file as context.

**Step 2: Ask for implementation, not architecture.**  
Instead of "build a payment module," I prompt: "Given the test file at tests/payment_test.py, implement the `ChargeProcessor` class in src/payment.py so the test passes." Keeping the scope small means the AI generates code I can verify line by line.

**Step 3: Review every suggestion.**  
I never accept a block of code without reading it. If I do not understand a line, I ask the model to explain it, then I rewrite it in my own words before saving.

**Step 4: Run the suite and commit.**  
If the tests pass and the linter is clean, I commit. If not, I treat the AI output as a draft, not a final answer.

## The Numbers I Track

I do not rely on vague feelings of speed. I time specific tasks:

- Writing REST endpoint boilerplate: **45 minutes** manually, **12 minutes** with AI-generated scaffolding plus review.
- Generating unit tests for a 200-line service module: **90 minutes** manually, **25 minutes** with AI drafting the cases and me filling in the assertions.
- Renaming a domain concept across 14 files: **40 minutes** manually, **8 minutes** with multi-file AI refactoring and a grep verification.

The time saved is real, but it is not uniform. Debugging AI-generated code that looks correct but mishandles an edge case can erase the entire gain.

## The Honest Trade-off

The biggest risk is comprehension debt. When AI writes the code, I am tempted to skip the mental work of modeling the data flow myself. Six months later, I am the one debugging a service I did not fully design, and the original context is gone. I now treat AI output like junior-level pull requests: useful, but requiring a senior review before it merges.

If you adopt this stack, start with one file type—tests, or boilerplate, or documentation—and measure your own time before expanding. The tools change less than the habit of verifying everything they produce.
