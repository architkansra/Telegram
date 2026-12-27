# Developer productivity with AI

# The Developer’s New Co-Pilot: How I Actually Use AI to Stop Drowning in Boilerplate

I used to spend my mornings writing the same five lines of code over and over again. Setting up the database connection, configuring the CORS headers, writing the basic CRUD endpoints. It wasn’t hard work, but it was tedious work. It was the "plumbing" of software development, and I hated plumbing.

Then I started integrating AI into my daily workflow. Not just as a chatbot I talk to, but as an active part of my IDE. Here is exactly how I use AI to boost my productivity, the specific tools I rely on, and the one major trade-off I’ve had to accept.

## The Shift from "Writing" to "Reviewing"

The biggest change isn’t that I write less code; it’s that I write *different* code. Before AI, I was the author. Now, I am the editor.

I use **GitHub Copilot** as my primary assistant because it lives directly in VS Code. It doesn’t just suggest the next line; it understands the context of the entire file. When I’m building a new feature, I type a comment like `// Fetch user data from API and cache it for 5 minutes`, and Copilot generates the function skeleton, including the error handling and the caching logic.

I don’t just hit tab and move on. I read the generated code. I check if the variable names make sense. I verify that the error handling covers the edge cases I care about. This process is faster than typing every character, but it requires more mental focus than pure typing. I’m not distracted; I’m evaluating.

## Concrete Tools in My Stack

Here are the specific tools I use daily and why:

1.  **GitHub Copilot (VS Code Extension):** For inline suggestions and whole-file generation. It’s seamless because it doesn’t require me to switch windows.
2.  **Cursor (Editor):** For more complex tasks, I switch to Cursor. It’s an editor built around AI. I can highlight a block of code and ask it to "refactor this to use async/await" or "add unit tests for this function." It feels like having a senior developer looking over my shoulder.
3.  **Notion AI:** For documentation. I used to dread writing READMEs and API docs. Now, I paste my code into Notion and ask it to "generate a README with installation instructions and usage examples." It’s not perfect, but it’s 80% there, and I only need to spend 20% of the time polishing it.

## A Specific Workflow: The "Boilerplate Buster"

Let me give you a concrete example. Last week, I needed to build a new endpoint for a REST API. Here’s how I did it:

1.  **Define the Interface:** I wrote the TypeScript interface for the request and response.
2.  **Generate the Controller:** I asked Copilot to generate the controller function based on the interface. It gave me the basic structure: `app.post('/users', async (req, res) => { ... })`.
3.  **Add Business Logic:** I filled in the logic for saving the user to the database.
4.  **Generate Tests:** I highlighted the controller function and asked Cursor to "generate Jest tests for this function, including happy path and error cases." It gave me a test file with three test cases.
5.  **Refine:** I ran the tests. One failed because I hadn’t handled a specific validation error. I fixed the code, re-ran the tests, and they passed.

Total time: 15 minutes.
Time without AI: 45 minutes.

The AI didn’t just write the code; it wrote the tests. That’s the real productivity gain. Writing tests is often the first thing developers skip because it feels like extra work. AI makes it easy, so I do it more often, which means fewer bugs in production.

## The Honest Trade-Off: The "Black Box" Feeling

Here’s the limitation I’ve had to accept: **I know less about the code I generate.**

When I write code line by line, I understand every decision. I know why I used a `for` loop instead of a `map` function. I know why I chose a specific library. When AI generates code, I might not understand every line, especially if it uses a library I’m not familiar with.

This leads to a dangerous habit: **copy-pasting without reading.**

I’ve caught myself accepting AI-generated code that has a subtle bug because I was in a hurry. The solution isn’t to stop using AI; it’s to change my mindset. I treat AI-generated code like code written by a junior developer. I review it rigorously. I run it. I test it. I don’t trust it until I’ve verified it.

This takes more mental energy than just typing, but it’s the price of speed. If you’re not willing to review the code, AI will make you faster at making mistakes.

## How to Start Today

You don’t need to buy expensive tools to start. Here’s how I recommend you begin:

1.  **Install GitHub Copilot** if you’re using VS Code. It’s the easiest entry point.
2.  **Start Small:** Don’t ask AI to write your entire app. Ask it to write a single function. Ask it to explain a piece of code you don’t understand.
3.  **Use Comments as Prompts:** The best way to get good code from AI is to write clear comments. Instead of `// do stuff`, write `// fetch user data from the API, handle network errors, and return a JSON response`.
4.  **Review Every Line:** Make it a habit to read every line of AI-generated code before you commit it.

## Conclusion

AI hasn’t replaced me as a developer. It has made me a more efficient developer. I spend less time on boilerplate and more time on architecture and problem-solving. But it requires a shift in mindset. I’m no longer just a coder; I’m a curator of code.

The tools are there. The productivity gains are real. But the responsibility for quality is still mine. Use AI to move faster, but never stop thinking.
