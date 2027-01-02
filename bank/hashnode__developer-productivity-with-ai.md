# Developer productivity with AI

# Stop Coding Like It’s 2019: How I Actually Use AI to Double My Output

I used to think AI coding assistants were just fancy autocomplete. I’d type a function name, hit tab, and get a generic `if-else` block. It was helpful, sure, but it didn’t change how I worked. I still spent 80% of my time writing boilerplate, setting up configurations, and hunting down why my Docker container wouldn’t start.

That changed when I stopped treating AI like a spell-checker and started treating it like a junior developer who knows everything but understands nothing.

Here is the concrete, step-by-step workflow I use to cut my development time in half. It’s not magic; it’s a specific way of interacting with the tool.

### 1. The "Context Dump" Before the First Line of Code

Most developers open an IDE, start typing, and only later realize they forgot a dependency. I do the opposite. Before I write a single line of logic, I open my AI chat and paste my `package.json` (or `requirements.txt`, `Cargo.toml`, etc.) and my directory structure.

I then give it this prompt:

> "Here is my project structure and dependencies. I want to build a [specific feature]. List the files I need to create, the libraries I might be missing, and the exact commands to install them. Do not write the code yet. Just plan."

This forces the AI to think about architecture before implementation. I’ve caught missing dependencies and incorrect library versions *before* I opened my editor. This step alone saves me from the "it works on my machine" debugging loop.

### 2. Generate Boilerplate, Then Refine

I don’t ask the AI to "write the whole app." I ask it to write the *skeleton*.

For a new REST API endpoint, I’ll say:

> "Create a TypeScript interface for `User`, a Prisma schema for `User`, and a basic Express router file that handles GET and POST requests. Use the existing project structure."

It generates the files. I review them. I notice it used `uuid` for IDs, but my project prefers `nanoid`. I tell it:

> "Replace `uuid` with `nanoid` in all generated files."

It updates them instantly. I copy-paste. Done. In the old days, this took me 15 minutes of typing and copy-pasting from Stack Overflow. Now it takes 30 seconds.

### 3. The "Explain This Mess" Step

This is where the real productivity boost happens. I write my logic, but it’s messy. I have a function that’s 50 lines long and does three things. I paste it into the AI and say:

> "Refactor this function. Break it into smaller, testable units. Add comments explaining *why* each step exists, not just *what* it does. Suggest unit tests for each new function."

The AI doesn’t just rewrite the code; it teaches me better patterns. I often find that my original logic was flawed, and the AI’s version is more efficient. I accept the refactored code, run my tests, and move on.

### 4. Debugging with Precision

When something breaks, I don’t just stare at the error log. I copy the error message, the relevant code snippet, and the stack trace into the AI. I add this context:

> "I’m getting this error when I run `npm test`. Here is the code for `UserService.ts` and the test file. What is the most likely cause? Provide a fix."

The AI often spots a subtle type mismatch or a missing `await` that I missed because I was tired. It gives me a specific line number and a suggested fix. I apply it, run the test, and it passes.

### The Honest Limitation: You Still Need to Know What You’re Doing

AI is not a replacement for understanding your codebase. It’s a replacement for *typing* and *searching*.

If you don’t understand the underlying technology, you’ll accept bad code. I’ve seen developers paste AI-generated code into production without reading it. That’s a disaster waiting to happen.

My rule: **I never paste code I don’t understand.** If the AI suggests a library I’ve never heard of, I research it. If it uses a pattern I’m unfamiliar with, I ask it to explain it. The AI handles the drudgery; I handle the judgment.

### Tools I Use

*   **Cursor**: An IDE built around AI. It feels like VS Code but with AI deeply integrated. I use it for most of my daily work.
*   **GitHub Copilot**: Great for inline suggestions while typing. I use it for quick boilerplate.
*   **ChatGPT (or similar)**: For broader architectural questions, debugging complex errors, and generating test cases.

### The Result

I used to spend 8 hours a day coding. Now I spend 4 hours coding and 4 hours reviewing, testing, and planning. The code is cleaner, the bugs are fewer, and I’m not burned out by the end of the day.

The key isn’t using AI more. It’s using it *smarter*. Stop asking it to write code. Start asking it to think with you.
