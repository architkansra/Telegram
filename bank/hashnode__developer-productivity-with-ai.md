# Developer productivity with AI

# How I Reclaimed 15 Hours a Week Using AI as a Co-Pilot, Not a Crutch

I used to spend my Friday afternoons drowning in boilerplate. You know the feeling: you have a complex business logic problem, but first, you have to write the CRUD endpoints, set up the database migrations, create the DTOs, and write the unit tests for edge cases that probably won’t happen. By the time I got to the actual logic, my brain was fried.

I decided to stop treating AI like a magic button that writes code for you and start treating it like a senior pair programmer who never sleeps but sometimes hallucinates. The shift didn’t happen overnight, but over the last six months, I’ve integrated AI into my workflow in a way that actually sticks. Here is exactly how I do it, the tools I use, and the one major trade-off I had to accept.

### The Setup: Context is King

The biggest mistake developers make is pasting a single function into a chat window and asking, "Fix this." AI doesn’t know your project structure, your naming conventions, or your database schema. It guesses.

My workflow starts with context. I use **Cursor** (cursor.com) as my primary editor because it indexes my entire codebase. When I ask a question, it doesn’t just see the file I’m looking at; it sees the related models, controllers, and utility functions.

1.  **I open the terminal** in the editor and run `grep` or `rg` (ripgrep) to find where a specific function is called across the project.
2.  **I highlight the relevant code blocks** (usually 3-5 files max) and paste them into the chat.
3.  **I specify the constraint.** Instead of "Write a function to sort users," I say, "Given this User model and this existing sorting utility, write a function that sorts users by last login, ensuring we don’t break the existing pagination logic."

### The Workflow: Generate, Verify, Integrate

I don’t let AI write the whole file. I use it for the tedious parts.

*   **Boilerplate Generation:** I ask AI to generate the initial structure for a new feature. "Create a REST endpoint for `/api/v1/orders` with POST and GET methods, using the existing `Order` model and `db` connection."
*   **Test Writing:** This is where I save the most time. I paste the function I just wrote and ask, "Write unit tests for this function, including edge cases for null inputs and database timeouts." I then review the tests. If the AI missed a case, I add it manually.
*   **Refactoring:** When I have a 200-line function, I ask, "Break this down into smaller, testable functions." I then manually inspect the output to ensure the logic hasn’t changed.

### The Tool: Cursor (cursor.com)

I recommend **Cursor** (cursor.com) for this workflow. It’s built on VS Code, so all your extensions work, but it has AI deeply integrated into the editor. You can command the editor to make changes across multiple files, which is invaluable for refactoring. It’s faster than switching between a browser-based chat and your code editor.

### The Honest Limitation: The "Illusion of Competence"

Here is the trade-off: AI makes you feel productive faster, but it can hide technical debt.

When AI writes code, it often uses generic patterns. It might create a new utility function when one already exists in your codebase. It might use a library you don’t need. If you don’t review the code closely, you end up with a codebase that works but is bloated and hard to maintain.

I’ve had to learn to read AI-generated code like I read my own. I don’t just copy-paste. I read every line. If I don’t understand why a specific import is there, I delete it and see if the code still works. This takes longer than blind copy-pasting, but it keeps my codebase clean.

### Concrete Steps to Start Today

1.  **Install Cursor** (cursor.com) and import your existing VS Code settings.
2.  **Index your codebase.** Let it crawl your project so it understands your architecture.
3.  **Start small.** Ask AI to write a test for a function you already know works. Compare the AI’s test with your manual test.
4.  **Use the "Composer" feature.** In Cursor, you can open a multi-file edit session. Describe the change you want, and it will propose edits across multiple files. Review each change before accepting.
5.  **Commit often.** AI can make mistakes. Commit your code before asking AI to refactor, so you can easily revert if it breaks something.

### Why This Works

AI doesn’t replace the developer; it replaces the drudgery. By offloading the boilerplate and the tedious testing to AI, I can focus on the architecture and the business logic. I’m not writing less code; I’m writing *better* code because I have more mental energy left for the hard parts.

The key is to stay in the driver’s seat. AI is the co-pilot, but you’re the one navigating. If you let it fly the plane without watching the instruments, you’ll crash. But if you use it to handle the routine tasks, you’ll reach your destination faster and with less fatigue.
