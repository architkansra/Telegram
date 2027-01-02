# Developer productivity with AI

# Stop Coding Faster, Start Thinking Clearer: How I Actually Use AI to Build Software

I used to think "developer productivity" meant typing faster. I’d buy mechanical keyboards with higher actuation points, install plugins that auto-formatted my code on every keystroke, and pride myself on hitting 80 words per minute while debugging.

It didn’t work. The bottleneck wasn’t my fingers; it was my context window. I was spending 70% of my time reading legacy code, hunting down obscure dependency conflicts, and writing boilerplate that didn’t matter.

Then I stopped trying to out-type the machine and started using AI as a junior developer who never sleeps but occasionally hallucinates. Here is the exact workflow I use to cut my development time in half, the specific tools I rely on, and the one trade-off that keeps me up at night.

## The Workflow: From Vague Idea to Deployed Feature

I don’t just paste a prompt and hit enter. That’s for beginners. I use a three-step loop that treats the AI as a collaborator, not a oracle.

### 1. The Context Dump
Before I write a single line of code, I dump the relevant file structure and the specific error log into the chat. I don’t ask it to "fix the bug." I ask it to "explain the root cause based on these logs."

*   **Tool:** I use **Cursor** (cursor.sh) for this. It’s an IDE fork that has the whole codebase indexed.
*   **Why:** Most AI tools only see the file you’re currently editing. Cursor sees the whole project. This reduces hallucinations by about 40% because it understands the broader architecture.

### 2. The Boilerplate Generator
I stop writing the mundane stuff. If I need to create a new REST endpoint, I don’t type the `GET`, `POST`, validation, and error handling manually.

I write a prompt like this:
> "Create a FastAPI endpoint for `/users/{id}` that returns a JSON object. Include Pydantic validation for the ID, a database connection handler, and a 404 error response if the user isn't found. Use the existing `database.py` connection pool."

It generates the code in seconds. I review it. I usually accept 90% of it.

### 3. The Unit Test Writer
This is the biggest time-saver. I write the feature code first, then I ask the AI to write the unit tests *for* that code.

*   **Tool:** **GitHub Copilot** in VS Code.
*   **Why:** It’s faster to let the AI write the test cases (edge cases, null values, boundary conditions) than to think of them all myself. I then run the tests. If they pass, I trust the code more. If they fail, I fix the code, not the test.

## The Specific Tools I Use Daily

1.  **Cursor (cursor.sh):** My primary editor. It has a "Composer" feature that can edit multiple files at once. I use this for refactoring. I’ll say, "Refactor this class to use dependency injection," and it will update five different files simultaneously.
2.  **GitHub Copilot:** For inline suggestions. I use it for the mundane: converting a `for` loop to a `map` function, or generating regex patterns.
3.  **ChatGPT (or Claude):** For architectural decisions. I paste my project structure and ask, "What are the potential security vulnerabilities in this setup?" It’s great for high-level thinking.

## The One Honest Limitation: The "Illusion of Competence"

Here’s the trade-off: **You stop learning the basics.**

When you let AI write your SQL queries, you stop understanding query optimization. When it writes your CSS, you stop knowing how flexbox works. I’ve seen junior developers who can build a full-stack app but can’t center a `div` without asking an AI.

My rule: **If the AI writes code I can’t explain in plain English, I don’t deploy it.**

I force myself to read every line the AI generates. If I don’t understand a function, I ask the AI to explain it *in simple terms*. If it still doesn’t make sense, I rewrite it manually. This keeps my skills sharp while still gaining the speed boost.

## How to Start Today

1.  **Install Cursor** if you’re not already using it. It’s the biggest leap in productivity I’ve made in five years.
2.  **Stop typing boilerplate.** If you’re writing the same 10 lines of code for the third time this week, ask the AI to generate it.
3.  **Review, don’t just copy-paste.** Treat the AI output as a draft, not a final product.

Developer productivity isn’t about typing faster. It’s about reducing the friction between your idea and the code. AI removes the friction. You still need to drive the car.
