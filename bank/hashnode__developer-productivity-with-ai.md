# Developer productivity with AI

# How I Actually Use AI to Stop Drowning in Boilerplate

I used to spend forty percent of my day writing the same three things over and over: CRUD endpoints, database migrations, and unit test scaffolding. It wasn’t hard work, but it was tedious. It was the "grunt work" that kept me from solving the actual business logic problems my company needed solved.

When I first started integrating AI into my workflow, I didn’t try to replace myself. I tried to replace the parts of my job that felt like a chore. The result wasn’t that I wrote code faster; it was that I wrote *better* code because I had more mental bandwidth to think about architecture rather than syntax.

Here is the concrete, unvarnished truth about how I use AI for developer productivity, the specific tools I rely on, and the one major trade-off that catches everyone off guard.

## The Workflow: From Context to Code

I don’t just ask AI to "write a function." I treat it as a pair programmer who has read the entire codebase but doesn’t know the current context. My process usually looks like this:

1.  **Context Dumping:** I paste the relevant interface definitions, database schema, and the specific error log or requirement into the chat. I don’t assume the AI knows what `UserDTO` looks like. I show it.
2.  **Boilerplate Generation:** I ask for the skeletal structure. For example, "Create a FastAPI endpoint that accepts this JSON payload, validates it against this Pydantic model, and inserts it into the PostgreSQL table `users`."
3.  **Refinement:** The AI gives me a working draft. I then ask it to add error handling, logging, and type hints.
4.  **Test Generation:** This is the biggest time-saver. I paste the function and ask, "Write three unit tests: one happy path, one validation error, and one database connection failure."

I use **GitHub Copilot** for inline suggestions while I type, and **Claude** or **ChatGPT** for deeper architectural discussions and complex refactoring tasks. Copilot is great for the "what comes next" moment, but Claude is superior when I need to explain *why* a certain pattern is better.

## The Concrete Numbers

In my last project, I tracked my time.
*   **Without AI:** Writing a standard REST API endpoint with validation, database connection, and two unit tests took me about 45 minutes.
*   **With AI:** The initial code generation took 2 minutes. Reviewing, tweaking, and integrating it took 15 minutes. Writing the tests took 10 minutes (AI wrote 80% of them).

That’s a **60% reduction in time spent on routine tasks**. It doesn’t sound like much per task, but when you have 20 endpoints in a sprint, that’s 10 hours of reclaimed time. I used that time to refactor the authentication middleware, which was a pain point I had been ignoring.

## The Honest Limitation: The "Confident Wrong"

The biggest trap isn’t that AI writes bad code; it’s that it writes *plausible* bad code.

AI models are probabilistic, not logical. They predict the next token based on patterns they’ve seen in millions of repositories. This means they are excellent at writing code that *looks* correct but might have subtle bugs, such as:
*   Using an outdated library method.
*   Creating a race condition in async code.
*   Assuming a database column exists when it doesn’t.

I learned this the hard way. I once accepted an AI-generated SQL query that looked perfect. It failed in production because it didn’t account for NULL values in a specific edge case. The AI didn’t "know" the data; it only knew the schema.

**My rule:** I never copy-paste AI code directly into production. I always read it line by line. I treat it as a draft, not a final product. If I don’t understand why the AI wrote something a certain way, I don’t trust it.

## Why This Matters for Long-Term Productivity

The goal isn’t to write less code; it’s to spend less time on code that doesn’t matter. By offloading the boilerplate to AI, I can focus on the domain-specific logic that actually drives value for the user.

If you’re just starting, don’t try to automate everything. Start with one repetitive task—like writing unit tests or generating documentation—and see how it fits into your flow. The tool is only as good as the context you give it. Be specific, be critical, and always verify.

That’s how I stay productive without burning out.
