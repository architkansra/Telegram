# Developer productivity with AI

# Coding Smarter, Not Harder: How I Reclaimed 15 Hours a Week with AI Pair Programming

I used to spend my Friday afternoons drowning in boilerplate. You know the type: setting up the basic structure for a new React component, writing the same three lines of CSS for a modal, or crafting the JSON schema for an API endpoint. It wasn’t hard work, but it was tedious. It was the "grunt work" that kept me from solving the actual business logic.

A year ago, I decided to stop fighting the repetition and start using it. I integrated AI pair programming into my daily workflow, not as a magic wand that writes the whole app, but as a highly efficient junior developer who never sleeps and never complains about syntax errors.

Here is exactly how I structured my workflow to save time, the specific tools I use, and the one major trade-off I had to accept.

### The Setup: Context is King

The biggest mistake developers make is pasting a single function into an AI chat and asking for a fix. That rarely works well because the AI lacks context. My process starts with **context injection**.

I use **Cursor** (cursor.sh) as my primary IDE because it indexes my entire codebase. When I ask a question, I don’t just ask; I reference the specific file structure.

1.  **Open the relevant file.**
2.  **Use the `@` symbol** to reference related files (e.g., `@types.ts`, `@api.service.ts`).
3.  **Ask for specific transformations.** Instead of "Write a login form," I say, "Create a login form using the `User` interface from `@types.ts` and the `login` method from `@api.service.ts`, ensuring it handles the 401 error state."

This reduces hallucination by 80%. The AI isn’t guessing; it’s reading the same code I am.

### Concrete Tactics for Daily Productivity

#### 1. The "Boilerplate Generator"
I stopped writing standard CRUD operations from scratch. I created a prompt template that I save in my AI’s custom instructions:

> "Act as a senior React developer. Generate a functional component named [ComponentName] that fetches data from [Endpoint], handles loading and error states, and maps the data to a table using [UI Library]. Use TypeScript interfaces."

This takes me from 0 to a working skeleton in 30 seconds. I then spend 5–10 minutes refining the styling and edge cases.

#### 2. Test Generation as a Safety Net
I used to dread writing unit tests. Now, I write the implementation first, then highlight the function and ask: "Generate Jest tests for this function, covering happy path, null input, and API failure."

I use **Vitest** with **React Testing Library**. The AI generates the test structure, and I review the assertions. This ensures that when I refactor later, I don’t break existing functionality. I’ve found that AI-generated tests are about 90% correct on the first try, saving me hours of debugging later.

#### 3. Refactoring Legacy Code
When I inherit a messy file, I don’t read it line by line. I paste the function into the AI and ask: "Identify three potential performance bottlenecks and suggest a refactored version using modern JavaScript patterns."

The AI often spots unused variables, unnecessary re-renders, or inefficient loops that I might have missed. I then apply the suggested changes and run my test suite.

### The Tools I Use

*   **Cursor (cursor.sh):** For IDE-integrated AI. It feels like coding with a partner who can see your whole project.
*   **GitHub Copilot:** For quick inline suggestions in VS Code when I’m not in Cursor.
*   **Notion:** To store my custom prompt templates and "cheat sheets" for common AI queries.

### The One Honest Limitation: The "Illusion of Competence"

The biggest risk with AI coding is over-trusting the output. AI is excellent at writing code that *looks* correct but has subtle logical errors, especially with complex business rules.

My rule: **Never paste AI code directly into production without reading it.**

I treat AI output as a draft, not a final product. I always ask myself: "Does this logic match what the user actually needs?" AI doesn’t know your business context unless you tell it. If I don’t review the code, I’ll end up with a fast, elegant solution to the wrong problem.

### How to Start Today

1.  **Pick one repetitive task** you do weekly (e.g., writing API routes, generating CSS utilities).
2.  **Create a prompt template** for that task.
3.  **Use it for one week.** Measure how much time you saved.
4.  **Review the output.** Ensure it fits your codebase’s style guide.

AI won’t replace developers, but developers who use AI will replace those who don’t. The key is not to let the AI write your soul out of the code. Keep your logic, your judgment, and your curiosity. Let the AI handle the syntax.
