# Developer productivity with AI

# How I Actually Use AI to Code Faster (Without Losing My Mind)

I used to think AI coding assistants were just fancy autocomplete. I was wrong. They are not just predicting the next word; they are predicting the next *intent*. But if you treat them like a magic wand, you will end up with a codebase that looks impressive but breaks the moment you touch it.

Here is how I structure my workflow to actually save time, not just generate more lines of code.

### 1. The "Context-First" Prompt Strategy

The biggest mistake developers make is asking for code without giving the AI the full picture. If I ask, "Write a function to sort this list," the AI gives me a generic solution. If I ask, "Write a function to sort this list of `User` objects by `last_login` date, handling null values, and returning a new array without mutating the original," I get production-ready code.

My rule is simple: **Never paste a single line of code into the chat without pasting the surrounding context.**

*   **Step 1:** Paste the interface or type definition.
*   **Step 2:** Paste the existing related functions.
*   **Step 3:** Describe the specific edge case you are trying to solve.

This reduces the back-and-forth iterations by about 70%. I stop saying "no, that's not what I meant" and start saying "yes, that's exactly it."

### 2. Using AI for the Boring Stuff (Boilerplate)

I don't use AI to write my core business logic from scratch. I use it to write the stuff that makes me groan.

*   **Unit Tests:** I paste a complex function and ask the AI to "Generate Jest tests for edge cases, including null inputs and API timeouts." It catches things I missed.
*   **Regex:** I describe the pattern I need in plain English ("match an email address but ignore the domain if it ends in .temp"), and it gives me the regex. I verify it, but I save 15 minutes of debugging.
*   **SQL Queries:** I describe the table schema and the join I need. It writes the query. I run it in my database client to check performance.

### 3. The "Explain This Code" Loop

When I inherit a messy codebase, I don't read it line by line. I paste a block of confusing code into the AI and ask: "Explain what this does in plain English, and identify any potential performance bottlenecks."

This is faster than reading the code myself because the AI summarizes the *intent* rather than just the *syntax*. It helps me understand *why* the code was written that way, which is often more important than *how* it works.

### 4. My Honest Limitation: The "Hallucination" Trap

AI is confident. It will invent a method that doesn't exist. It will suggest a library that is outdated. It will write code that looks perfect but has a subtle logical error.

**My rule:** I never paste AI-generated code directly into production. I always read it. I treat it as a junior developer's draft. If I don't understand a line, I don't trust it.

The trade-off is that you have to be a better reviewer than you used to be. You are no longer just writing code; you are curating it.

### 5. Tools I Use

*   **Cursor:** An IDE that integrates AI deeply. It lets me highlight code and ask questions in context. It’s faster than switching between a browser and my editor.
*   **GitHub Copilot:** Good for inline suggestions while typing. I use it for quick snippets and boilerplate.
*   **ChatGPT (or similar):** For brainstorming architecture and explaining complex concepts.

### Final Thought

AI doesn't replace developers. It replaces developers who don't use AI. The goal isn't to write less code; it's to write *better* code, faster. Focus on the problem, not the syntax. Let the AI handle the syntax. You handle the logic.
