# Developer productivity with AI

# Stop Chasing Hype: How I Actually Use AI to Ship Code Faster

I used to think "developer productivity" meant buying the most expensive IDE plugins or switching to the fastest language. I spent years optimizing my local environment, tweaking keybindings, and arguing about tabs versus spaces. It felt productive, but my output didn’t change.

The real shift happened when I stopped treating AI as a magic wand and started treating it as a junior pair programmer who reads documentation faster than I do but occasionally hallucinates syntax.

Here is the concrete, unglamorous workflow I use daily to cut my coding time in half. It’s not about replacing yourself; it’s about removing the friction between your idea and the first line of code.

### 1. The "Boilerplate Batcher" Strategy

The biggest time sink in any project is not writing the core logic; it’s writing the setup. Authentication scaffolding, database migrations, API route structures, and error handling wrappers.

**My Workflow:**
I don’t ask AI to "write the app." I ask it to generate the *structure* for a specific, repetitive task.

*   **Prompt Example:** "Create a FastAPI endpoint structure for a user registration endpoint. Include Pydantic models for input validation, a database session handler, and a basic email verification mock. Use Python 3.11+ type hinting."
*   **Result:** In 10 seconds, I have 50 lines of code that I would have spent 45 minutes writing and debugging.
*   **The Human Step:** I review the imports. I check if the database session handling matches my project’s existing pattern. I paste it in.

**Why this works:** You are not delegating the *thinking*; you are delegating the *typing*. The cognitive load of remembering the exact syntax for a new library is removed.

### 2. Contextual Code Review, Not Just Syntax Checking

Linters catch syntax errors. AI catches logical errors and architectural mismatches.

**My Workflow:**
When I finish a function, I paste it into the AI with a specific constraint: "Act as a senior engineer. Review this function for potential edge cases, performance bottlenecks, and readability issues. Do not rewrite it yet; just list the issues."

*   **Common Findings:**
    *   "You are calling the database inside a loop. This is an N+1 query problem."
    *   "This error handling swallows the exception without logging it."
    *   "The variable name `data` is too vague; rename it to `user_profile`."

**The Trade-off:** AI can miss context. If your project has a custom `db_session` object that behaves differently than standard SQLAlchemy, the AI might suggest a standard pattern that breaks your specific implementation. Always verify the suggested fix against your actual codebase.

### 3. Generating Tests from Requirements, Not Code

Writing tests is often an afterthought. But if you describe the *behavior* to the AI, it can generate the test cases before you even write the production code.

**My Workflow:**
1.  Write a natural language description of what the function should do.
    *   *Example:* "The function should return a 404 error if the user ID is not found, and a 200 with the user object if found."
2.  Ask the AI to generate pytest cases for these scenarios.
3.  Run the tests. They fail (because the code doesn’t exist yet).
4.  Write the minimal code to make the tests pass.

This is Test-Driven Development (TDD) on steroids. You are ensuring your code meets the requirements from day one.

### 4. The "Explain This Mess" Shortcut

When you inherit a codebase or return to a project after six months, you spend hours reading code. AI can summarize it.

**My Workflow:**
Paste a complex function into the AI and ask: "Explain what this function does in plain English. What are the inputs, outputs, and side effects?"

*   **Result:** You get a 3-sentence summary that saves you 20 minutes of tracing variable states.
*   **The Limitation:** AI can misinterpret complex business logic. It might say "this sorts the list" when it actually "filters and sorts based on a hidden flag." Always verify the summary against the actual code.

### 5. Documentation That Doesn’t Suck

Documentation is the first thing to rot. I use AI to keep it alive.

**My Workflow:**
After completing a feature, I paste the new code and ask: "Generate a README snippet for this module. Include usage examples, required environment variables, and a brief description of the API endpoints."

I then edit the output to add project-specific context (like internal team conventions) and paste it into the docs.

### The Honest Limitation: AI Doesn’t Know Your Business Logic

The biggest risk is assuming the AI understands your unique business rules. It doesn’t. It only understands patterns.

*   **The Trap:** AI will suggest a generic solution that works for 90% of cases but fails for your specific 10% edge case.
*   **The Fix:** Always ask the AI to "list assumptions it is making." If it assumes a user is always active, but your system allows inactive users, you’ll spot the mismatch immediately.

### Tools I Use Daily

*   **Cursor:** An IDE built around AI. It lets me edit code in natural language. It’s not just a chat box; it’s a full editor.
*   **GitHub Copilot:** For inline suggestions while typing. Good for quick syntax fixes.
*   **Claude (via web):** For longer, contextual conversations where I need to paste entire files for review.

### Final Thought

Productivity isn’t about writing code faster. It’s about spending less time on the parts of coding you hate (boilerplate, testing, documentation) and more time on the parts you love (solving problems, designing systems).

AI handles the boring stuff. You handle the hard stuff. That’s the real productivity gain.
