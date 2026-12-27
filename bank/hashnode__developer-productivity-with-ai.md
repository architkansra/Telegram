# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend afternoons writing the same boilerplate: controller methods, validation schemas, repetitive test cases, and pull request descriptions that nobody reads until something breaks. I still write the logic, but now I let AI handle the mechanical parts while I focus on the decisions that actually matter.

Here is the workflow I have settled into, the tools I use, and the one trade-off I cannot ignore.

## The tools in my rotation

I do not rely on a single chat window. I use three tools for different jobs:

- **Cursor** for inline code edits inside my editor. I highlight a function, press the shortcut, and ask it to refactor or add error handling.
- **GitHub Copilot** for autocomplete. It suggests the next ten lines as I type, which is most useful for repetitive patterns like mapping database rows to domain objects.
- **Claude** for architecture and explanation. When I need to understand why a legacy service behaves a certain way, I paste the relevant files and ask it to trace the data flow.

I do not pay for every tool at once. I started with just Copilot, added Cursor when I needed multi-file edits, and kept Claude for the hard design questions.

## My daily loop

This is the sequence I follow for a typical feature ticket.

**Step 1: Give the AI context, not just a task.**  
Before I ask for code, I paste the interface I am implementing, one example of how it is called elsewhere in the codebase, and the test file I need to satisfy. A bad prompt is "write a user service." A good prompt is "write a `createUser` method that validates email uniqueness against the `users` table, returns a `UserDTO`, and throws `DuplicateEmailError` when the email exists. Here is the repository interface and an existing test case."

**Step 2: Generate options, then choose.**  
I ask for three variations of the same function—one verbose, one concise, one using a library I already depend on. I pick the one that matches my team's style, then I edit it by hand. I never copy-paste AI output directly into a commit.

**Step 3: Run the existing suite before I touch anything.**  
If I am modifying old code, I run the tests first to establish a baseline. Then I apply the AI suggestion and run them again. If a test fails, I read the error, ask the AI to explain the failure in the context of my codebase, and fix it myself.

**Step 4: Write the commit message last.**  
I paste the diff into the chat and ask for a conventional commit message. I edit it to remove fluff and make sure it describes the *why*, not just the *what*.

## Where it saves the most time

Boilerplate is the obvious win. A standard CRUD endpoint with validation, serialization, and a basic test used to take me forty minutes. With AI generating the scaffold and me reviewing it, I am down to about fifteen minutes. That is not because the AI writes better code than I do; it is because I do not have to type the same import statements and property mappings ten times a day.

Regex and shell commands are another high-return use case. Instead of searching Stack Overflow for a bash one-liner to rename files in nested directories, I describe the directory structure and get a command I can verify in ten seconds.

Code review is faster too. I paste a diff into the chat and ask it to spot missing null checks or inconsistent error handling. It catches about half the low-hanging issues before a human reviewer sees them.

## The honest limitation

AI does not know my private APIs, undocumented database quirks, or the three-year-old decision to store dates as strings in one specific table. It will
