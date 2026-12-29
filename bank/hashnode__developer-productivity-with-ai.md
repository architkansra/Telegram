# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Everything

I used to spend entire afternoons writing the same CRUD controllers, mapping request bodies to database models, and hand-writing unit tests for every getter and setter. Now I start most of those files with an AI suggestion, review it, and move on to the parts that actually require thinking.

## The tools I keep open

I run three tools side by side during a normal work session:

- **GitHub Copilot** inside VS Code for inline autocomplete as I type.
- **Cursor** for refactoring across multiple files and asking questions about the local codebase.
- **Claude** or **ChatGPT** in a browser tab for architecture decisions, regex generation, and explaining legacy code I did not write.

I pay for the individual plans. The combined cost is roughly the same as one dinner out per month, and I consider it part of my tooling budget like a JetBrains license or a cloud database.

## My daily workflow

Step 1: Write a failing test first. I describe the behavior in plain English, then ask the AI to generate the test case in the project's existing style. I paste it in, run it, and watch it fail.

Step 2: Ask the AI to implement the function that makes the test pass. I paste the test file into the chat and specify the language, framework, and any constraints, such as "do not use external dependencies" or "return a 409 conflict if the record already exists."

Step 3: Review every line. I do not accept a suggestion just because it compiles. I check for off-by-one errors, hardcoded secrets, and missing null checks. If something looks unfamiliar, I ask the AI to explain it before I merge it.

Step 4: Run the full test suite and the linter. AI-written code often passes the immediate test but breaks a different test three files away.

Step 5: Commit with a message that describes what changed, not that AI wrote it. My git history should read like a human maintained it.

## Where the time actually goes

The biggest win is boilerplate. A standard Express route with validation, error handling, and database calls used to take me twenty to thirty minutes. With AI generating the first draft, I can have a working version in under five minutes, most of which is spent correcting assumptions about my schema.

Unit tests are the second big win. I can generate five to ten test cases in the time it used to take me to write one, which means I actually test edge cases instead of skipping them because I was tired.

Regex is a smaller but frequent time-saver. Instead of spending twenty minutes on a Stack Overflow rabbit hole, I describe the pattern I need and paste the result into a tester before it touches production code.

Documentation is faster too. I feed a function to the AI and ask for a README-style explanation. It is not perfect, but it gives me a first draft that I edit rather than stare at a blank page.

## The honest limitation

AI writes code that looks correct but fails under conditions I did not think to test. I have merged AI-generated functions that handled the happy path perfectly but crashed when the database returned an empty array or when the API responded with a 429. Because the code reads cleanly, it is easier to overlook during review. I treat every AI suggestion as untrusted legacy code until the test suite proves otherwise.

There is also a trade-off in muscle memory. When I let the AI write every loop and every type definition, I find myself slower when I have to code on a whiteboard or debug in a bare terminal without autocomplete. I still write small functions by hand on purpose so I do not forget how the pieces fit together.

## Rules I follow

- Never paste production secrets, API keys, or real customer data into a
