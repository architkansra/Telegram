# Developer productivity with AI

# AI in My Daily Developer Workflow

I inherited a 200-line Python function that parsed CSV exports from three different vendors. It was fragile, undocumented, and I needed to add a fourth vendor. My first instinct was to read every line, trace the edge cases, and write the new branch by hand. Instead, I copied the function into a chat window and asked the model to explain the control flow. It returned a structured summary in about thirty seconds. That saved me roughly fifteen minutes of reading, and it gave me a map I could verify against the actual code.

I do not treat AI as a replacement for engineering judgment. I treat it as a force multiplier for the parts of the job that are repetitive, well-bounded, and easy to verify. Here is how I use it, what tools I reach for, and where I draw the line.

## The workflow I actually follow

### 1. Boilerplate and scaffolding
When I start a new service, I spend the first hour on folders, configuration files, and route registrations. I prompt the model to generate the skeleton for a REST endpoint in the framework I am using, including input validation and error handling. It usually produces 40 to 60 lines of usable code. I paste it into my IDE, run the linter, and delete what does not match our project conventions. This turns a 40-minute setup task into an eight-minute review task.

### 2. Understanding legacy code
Before I touch a module I did not write, I paste a single function—usually under 100 lines—into the model and ask for a plain-language explanation of inputs, outputs, and side effects. I compare the answer to the source code. If the model invents a behavior that does not exist, I know immediately that either the code is obscure or the explanation is wrong. Either way, I have a hypothesis to test instead of a blank page.

### 3. Writing tests
I write the first test case myself to define the expected behavior. Then I ask the model to generate additional cases for boundary conditions, invalid inputs, and concurrency. For a typical CRUD endpoint, this adds 15 to 20 test functions in seconds. I run the suite, fix the failures, and keep what passes. The model rarely gets the assertions perfect on the first try, but it catches edge cases I would have postponed until production.

### 4. Refactoring
When a method grows past 60 lines, I ask the model to suggest smaller, named functions with clear responsibilities. I paste the method, request the refactor, and apply the changes manually. I never accept a refactor blindly. I run the existing test suite before and after. If coverage drops or behavior shifts, I revert.

### 5. Documentation
Docstrings and README sections are the first thing I delegate. I paste a function signature and a brief description of what it does, then ask for a docstring in the project’s standard format. I edit for accuracy and tone. The same goes for changelog entries: I list the bullet points, and the model formats them.

## My setup

I use an IDE extension that connects to a large language model through an API key. I keep the context window tight: one file, one function, or one error stack trace at a time. Dumping an entire codebase into the prompt produces noise and wastes tokens. I save successful prompts as snippets so I do not rewrite them.

For code generation, I prefer models trained heavily on public repositories. For security review, I use a separate model with a stricter system prompt that flags hardcoded secrets, SQL injection patterns, and missing authorization checks.

## The honest limitation

AI writes plausible code faster than I can read it. That is the trap. A generated function can look correct, pass a smoke test, and silently m
