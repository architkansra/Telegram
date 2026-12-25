# Developer productivity with AI

# How I Actually Use AI to Stop Drowning in Boilerplate

I used to spend forty percent of my day writing the same five lines of code over and over. Setting up a new React component? Boilerplate. Connecting to a database? Boilerplate. Writing unit tests for a simple utility function? You guessed it. Boilerplate.

It wasn’t that I was a slow coder. It was that I was a slow *context-switcher*. Every time I had to type out the same imports, the same error handling structures, or the same API response parsers, I broke my flow. I’d get into a "zone" for twenty minutes, only to be pulled out by the mundane task of typing `const [state, setState] = useState(null);` for the tenth time that hour.

Then I stopped trying to "learn AI" as a magic wand and started treating it as a junior developer who knows everything but has no memory. Here is exactly how I integrated AI into my daily workflow to reclaim that time, along with the one trade-off that catches me off guard.

### The Setup: It’s Not About the Chat, It’s About the Context

Most people open a chat window and ask, "Write me a login form." That’s inefficient. I don’t want a generic login form; I want a login form that fits *my* specific project structure.

I use a local LLM instance (I run a quantized version of Llama 3 on my machine via Ollama) connected to my IDE’s context. This means when I highlight a block of code, the AI doesn’t just see the snippet; it sees the file it’s in, the imports at the top, and the types defined in my `types.ts` file.

**The concrete step:** I don’t just ask for code. I ask for *refactoring*. I’ll write a messy, functional component, highlight it, and say: "Refactor this to use TypeScript interfaces, add proper error handling, and extract the API call into a custom hook."

The result isn’t just code; it’s code that matches my existing architecture. This reduces the "merge conflict" anxiety because the AI isn’t inventing new patterns; it’s adapting to mine.

### The Workflow: Three Specific Uses

**1. The "Explain This Legacy Code" Step**
Before I touch a piece of code I didn’t write, I paste it into the AI with the prompt: "Explain what this function does in plain English, and list any side effects." This saves me from spending an hour debugging a function because I misunderstood its purpose. I don’t trust the AI to *fix* it yet; I trust it to *translate* it.

**2. The Test Generator**
I write the production code first. Then, I select the function and ask the AI to "Write three Jest tests: one for the happy path, one for the error case, and one for an edge case." I review the tests, run them, and if they pass, I keep them. If they fail, I debug the AI’s assumption. This has cut my testing time by roughly 60%.

**3. The Documentation Draft**
After I’m done with a feature, I don’t write docs from scratch. I paste the final code and ask: "Generate a README section for this component, including props, usage example, and edge cases." I then spend ten minutes editing the output to make it sound human. It’s faster than starting from a blank page.

### The Tool Stack

*   **Ollama:** For running local models. It’s free, private, and doesn’t send my code to a cloud server.
*   **Continue.dev:** An VS Code extension that integrates Ollama directly into my editor. I can ask questions in a sidebar without leaving my code.
*   **Cursor:** For heavier refactoring tasks. It’s an AI-first IDE that understands my entire codebase. I use it when I need to refactor a whole module, not just a single function.

### The Honest Limitation: The "Confident Hallucination"

Here’s the trade-off: AI is *too* good at sounding right.

I once asked it to refactor a database query. It wrote clean, modern SQL. I deployed it. It worked. But it was using a JOIN syntax that was slightly inefficient for our specific dataset size. The AI didn’t know our data volume; it only knew the syntax.

I had to spend time *verifying* the AI’s output instead of just trusting it. This is the key shift: **AI is not a replacement for review; it’s a replacement for typing.**

If you treat AI as a source of truth, you’ll make mistakes. If you treat it as a source of *drafts*, you’ll move faster.

### How to Start Today

1.  **Pick one repetitive task.** Maybe it’s writing API endpoints. Maybe it’s writing CSS for a new component.
2.  **Use a local model first.** Try Ollama. It’s free and keeps your code private.
3.  **Ask for explanations, not just code.** Before you paste AI-generated code into production, ask it to explain *why* it made certain choices. This builds your understanding and helps you catch errors.
4.  **Review everything.** Always. Even if it looks perfect.

Developer productivity isn’t about typing faster. It’s about thinking clearer. AI handles the typing. You handle the thinking.
