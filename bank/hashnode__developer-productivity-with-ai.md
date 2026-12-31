# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

The last time I had to refactor a 2,000-line payment processing module, I spent two days reading code before writing a single line. Now I start by asking the model to map the data flow between functions, then I verify the map against the actual source. That shift alone turned a two-day excavation into a four-hour task.

Here is the system I use, the tools in my stack, and where I draw the line.

## My daily workflow

I treat AI as a pair programmer who types fast but needs constant supervision. I never paste an entire codebase into a chat window. Instead, I feed it targeted context and review every suggestion before it reaches my editor.

### Step 1: Generate boilerplate, not architecture

When I start a new feature, I write the interface first—function signatures, input types, and expected outputs. Then I ask the model to fill in the implementation.

Example prompt structure:

> Implement a TypeScript function that validates a CSV upload. Input is a File object. Return a promise resolving to { valid: boolean; errors: string[] }. Reject files larger than 10 MB. Reject rows missing required columns: id, email, amount. Use only the standard library.

This saves me roughly 60 to 90 minutes of typing per feature. I still write the type definitions myself because that is where my domain knowledge lives.

### Step 2: Write tests before the code

I ask the model to generate failing unit tests based on my interface, then I implement until they pass. In a recent session, I generated 40 test cases for a date-range parser. 34 passed on the first run. The six that failed revealed edge cases I had not considered, such as leap years and time-zone offsets.

I use pytest for Python projects and Jest for TypeScript. The model knows the syntax for both, but I always run the test suite locally before committing.

### Step 3: Explain legacy code

When I inherit code with no documentation, I copy a single function into the chat and ask:

> Explain this function line by line. Identify side effects, global state mutations, and error handling gaps.

This is faster than asking a teammate to walk me through it, and it creates a written record I can paste into the project wiki. I treat the explanation as a hypothesis, not truth. I verify by running the function with sample inputs.

### Step 4: Debugging with stack traces

When I hit a production error, I paste the stack trace and the relevant function into the chat. I ask for three likely causes and a fix for each. I do not copy-paste the fix directly. I use it as a starting point, then trace the logic myself to make sure the root cause is actually addressed.

This cut my debugging time on a race condition from about six hours to roughly 90 minutes. The model pointed me to a shared mutable object I had overlooked.

## Tools I actually use

- **GitHub Copilot** for inline autocomplete inside VS Code. It handles repetitive patterns well, such as mapping API responses to domain models.
- **Cursor** for refactoring across multiple files. Its ability to read the project structure helps when I need to rename a concept everywhere it appears.
- **ChatGPT** and **Claude** for architecture discussions and test generation. I switch between them depending on which model handles the specific language better.
- **Obsidian** to store prompts that work well. I keep a library of reusable prompt templates so I do not rewrite them from scratch.

I do not use browser extensions that inject AI into every text field. I find the context switching breaks my focus more than it helps.

## Numbers I track

I keep a simple log of tasks where AI was involved:

- Boilerplate setup: down from
