# Developer productivity with AI

# AI in My Daily Developer Workflow

I use AI coding tools because I was tired of spending an hour on a regular expression that should take five minutes. That realization changed how I ship code: these tools are not replacements for thinking. They are force multipliers for the parts of programming that feel like grinding.

Here is the workflow I actually run, with the tools and numbers I track.

## My setup

I work in VS Code with GitHub Copilot enabled for inline autocomplete. When I need to reason through architecture or debug a confusing error, I open a separate chat window—usually Claude or ChatGPT—and paste code or stack traces there. I do not use AI to commit code on my behalf. Every line that reaches production passes through my review first.

## The workflow I follow

**Step 1: Write a failing test first.**  
I spend about five minutes defining the input and expected output. This gives me a spec before any code exists.

**Step 2: Ask the AI to implement the function.**  
I paste the test and a one-sentence description of the edge cases I care about. The AI typically returns 30 to 60 lines of code.

**Step 3: Review every line.**  
I do not copy-paste blindly. I rename variables to match my codebase, remove unused imports, and rewrite any logic that looks clever but opaque. This review usually takes 10 to 15 minutes.

**Step 4: Run the tests and refactor.**  
If the tests pass, I run the linter and trim the implementation. A recent data-transformation function came back from the AI at 44 lines. After my review, it was 19 lines and easier to read.

## Where I actually use it

- **Boilerplate:** API route handlers, React form components, and SQL migration files. AI writes the first draft; I add validation and error handling.
- **Debugging:** I paste a stack trace and the surrounding function. The AI returns three or four likely causes. I verify each one against the actual code.
- **Legacy code:** I paste an unfamiliar module and ask for a plain-language summary of what it does. This saves me from reading 200 lines of undocumented logic just to change one parameter.

## The honest trade-off

AI-generated code often looks correct at a glance but hides subtle security issues or edge-case bugs. I spend as much time reviewing AI output as I would writing the code myself, just a different kind of work. If I skip that review, technical debt accumulates faster than it would if I had typed every line myself.

AI does not write production code for me. It writes drafts that I sign my name to.
