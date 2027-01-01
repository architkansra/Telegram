# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend entire afternoons staring at a blank test file, waiting for the right edge cases to occur to me. Now I open the same file, paste the function I just wrote, and ask for ten test cases covering happy paths, invalid inputs, and boundary conditions. The first draft is rarely perfect, but it gives me something to argue with instead of a blinking cursor.

My current setup pairs an inline autocomplete tool with a chat interface for larger refactors. The autocomplete handles the small stuff: import statements, repetitive API payload shapes, and the boring glue code between components. The chat interface handles structural decisions. When I need to turn a 400-line utility file into four focused modules, I paste the file and ask for a dependency graph and a split plan. I review every suggestion before I accept it, but the initial architecture takes minutes instead of hours.

Here is how the workflow breaks down in practice.

### Boilerplate generation

When I start a new integration, I write the interface definition first—usually a TypeScript type or a Go struct describing the request and response. Then I feed that definition to the assistant and ask for the client code: error handling, retry logic, and response parsing.

A typical integration that used to take me four hours now takes about ninety minutes. The time savings come from not typing the same `if err != nil` blocks or `try/catch` wrappers twenty times. I still write the business logic myself. The AI writes the scaffolding; I decide what goes inside it.

### Tests as a forcing function

I treat AI-generated tests as a conversation, not a final answer. My process looks like this:

1. Paste the function into the chat.
2. Ask for test cases covering normal input, empty input, null input, and one intentionally wrong type.
3. Run the test suite.
4. Fix the cases the AI hallucinated or misunderstood.
5. Add one edge case of my own that the AI missed.

Last month I had a date-parsing function that accepted three different formats. The AI generated eight test cases. Six passed immediately. Two failed because the AI assumed a timezone offset my library does not support. Fixing those two took five minutes. Writing all eight from scratch would have taken thirty.

### Refactoring without breaking things

I use the chat interface to explain code I did not write. When I inherit a legacy module, I paste a function and ask: "What does this do, and where are the side effects?" The answer is usually 80 percent correct. The other 20 percent is where I learn something the documentation never mentioned.

For refactors, I ask for a plan before any code changes. "Break this file into three modules without changing the public API." Once I approve the plan, I apply changes one module at a time and run the test suite after each step. If a test breaks, I know exactly which module introduced the regression.

### The honest limitation

The biggest trade-off is that I sometimes accept code that works but that I do not fully understand. When that code breaks in production six weeks later, I spend longer debugging it than I saved writing it. AI is excellent at producing plausible-looking code, and plausible is not the same as correct. I now make a rule: if I cannot explain a block of code to a teammate in two sentences, I do not merge it, regardless of who wrote the first draft.

### What I keep and what I discard

I keep AI for boilerplate, test scaffolding, and explaining unfamiliar code. I discard it for architecture decisions, security-sensitive logic, and anything involving proprietary algorithms I do not want to send to an external model. The productivity gain is real, but only when I treat the assistant as a junior developer who writes fast and needs constant code review—not as a replacement for my own judgment.
