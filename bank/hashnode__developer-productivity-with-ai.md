# Developer productivity with AI

# How I Use AI to Ship Code Faster (Without Trusting It)

I stared at a 300-line legacy service that converted CSV uploads into invoices. The logic was tangled, the tests were missing, and I had an afternoon to refactor it. I did not ask AI to "build the feature." I asked it to explain one function at a time, then used those explanations to write tests before touching the original code. That afternoon, I replaced the whole module with 90 lines and a test suite that caught three edge cases I would have missed manually.

Here is how I actually use AI in my daily work, the tools I keep installed, and the one trade-off I cannot ignore.

## My Stack

I run three tools side by side, depending on whether the code is proprietary or open source.

- **GitHub Copilot** for inline autocomplete inside VS Code. It handles imports, boilerplate, and repetitive API shapes.
- **Cursor** for multi-file refactoring. I highlight a directory, describe the change, and let it propose edits across components and types.
- **Ollama** running a local model when I paste snippets that contain customer data or internal endpoints. Nothing leaves my machine.

I do not use AI to generate architecture. I use it to generate code after I have already decided the architecture.

## The Workflow I Follow

Every time I reach for AI, I follow the same five steps. Skipping any of them is how bugs get shipped.

**Step 1: Write the test first.**  
I write a failing test that describes the behavior I want. AI cannot design requirements; it can only satisfy them.

**Step 2: Prompt with context, not just a task.**  
Bad prompt: "Write a function to parse dates."  
Good prompt: "Write a TypeScript function that parses `YYYY-MM-DD` strings, rejects invalid dates like February 30, and returns a `Result<Date, ParseError>`. Use only the standard library. Do not use external date packages."

**Step 3: Read every line before accepting.**  
I never tab through Copilot suggestions without reading them. If I cannot explain what a line does to a teammate, I delete it and write it myself.

**Step 4: Run the test suite.**  
The test from Step 1 must pass. Then I run the full suite for that module. AI often writes code that passes the obvious case and breaks the adjacent one.

**Step 5: Commit only if I can defend it.**  
If a code reviewer asks why I chose this approach, the answer cannot be "AI suggested it." The answer must be my own.

## Concrete Examples

**Boilerplate reduction**  
I needed a React form with ten fields, validation, and submission handling. Writing the skeleton by hand takes me about forty minutes. I described the schema to the AI, reviewed the generated component, and trimmed it to match our existing design system. Total time: twelve minutes. The saved time went into writing edge-case tests for empty submissions and max-length inputs.

**Regex**  
I needed a regex to validate a custom identifier format: two letters, a dash, four digits, an optional suffix. I would normally spend twenty minutes testing it in a regex playground. I described the rules to the AI, copied the pattern into a unit test with five positive and five negative cases, and verified it in ninety seconds.

**Refactoring legacy conditionals**  
A service had a nested `if-else` block six levels deep that determined shipping eligibility. I pasted the block into Cursor and asked it to flatten the logic into guard clauses. It returned a version that was shorter but changed the order of two checks. I caught that during review, reordered them, and ended up with a function that was easier to test because each branch was isolated
