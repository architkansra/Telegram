# Developer productivity with AI

# How I Use AI to Ship Code Without Losing My Mind

I spend most of my writing time in a text editor, not a chat window. When I need to build a new API endpoint, I do not ask an AI to generate the entire feature at once. I open the file, highlight the function signature, and ask for a docstring and three unit tests. Then I write the implementation myself, run the tests, and only then ask the AI to refactor the messy parts.

That is the core rule I have stuck to for years: AI writes snippets, I write systems.

## My daily workflow

I break every task into pieces small enough to fit in a single prompt. If I am adding a pagination component to a React table, I do not paste the whole table component and ask for pagination. I copy just the data-fetching hook and the column definitions, then ask: "Add cursor-based pagination to this hook. Return the new hook and a usage example."

Here is the sequence I follow:

1. **Write a failing test first.** I write one test that describes the behavior I want. It fails because the code does not exist yet.
2. **Ask for an implementation skeleton.** I paste the test and the surrounding file into my editor's AI chat. I ask for the minimum code to make the test pass.
3. **Run the test suite.** If it passes, I move on. If it fails, I paste the error message back into the chat and ask for a fix.
4. **Refactor only after it works.** Once the test is green, I ask: "Refactor this function for readability. Keep the same public interface and do not change behavior."
5. **Review every line.** I read the AI-generated code as if a junior teammate wrote it. I do not merge anything I cannot explain.

## Numbers I track

I measure productivity by cycle time, not lines of code. Before I integrated AI into my editor, a standard CRUD endpoint with validation, database writes, and tests took me about four hours. Now it takes roughly two and a half hours. The time savings come almost entirely from boilerplate: writing repository interfaces, mapping DTOs, and generating test fixtures.

On test writing specifically, I am about twice as fast. I used to spend forty minutes writing edge-case tests for a single utility function. Now I spend fifteen minutes reviewing AI-generated cases and writing the two or three it misses.

## One honest limitation

The code AI writes is usually syntactically correct but logically shallow. It handles the happy path well and often misses error states, race conditions, or unusual input shapes. Because it looks polished, I am tempted to trust it more than I should. I have merged AI-generated code that passed every test but failed under concurrent load because the AI did not consider transaction isolation. That trade-off is real: I write code faster, but I spend more time reviewing it to catch the subtle mistakes the AI does not see.

## What I will not do

I never paste API keys, database credentials, or customer data into an AI chat window, even if the tool promises privacy. I also do not let AI choose my architecture. It can suggest a folder structure or a design pattern, but I decide where boundaries live. The AI is a pair programmer who types fast and knows a lot of syntax; I am still the engineer responsible for the system.

If you want to adopt this, start with one file. Pick a function you have written before, ask the AI to write tests for it, and compare the results to what you would have written. Expand from there only when the review process feels faster than writing from scratch.
