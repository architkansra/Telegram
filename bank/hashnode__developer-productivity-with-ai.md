# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend hours writing the same boilerplate for every new API endpoint: validation schemas, error handlers, and repetitive database queries. Now I treat AI as a pair programmer who types fast but needs constant supervision. Here is the exact setup I use, the numbers I track, and the one trade-off I had to accept.

## My tool stack

I run three tools in parallel, depending on where the code is going:

- **GitHub Copilot** inside VS Code for inline autocomplete and chat-based explanations.
- **Cursor** for large refactors across multiple files, because it can index an entire repository and suggest edits that span folders.
- **Ollama** running a local code model when I am working on proprietary code that cannot leave my machine.

None of these replace my editor. They sit inside it.

## A concrete example: building a form handler

Last month I needed a React form that submitted to a REST API, validated fields client-side, and displayed inline errors. Without AI, I would copy an old component, strip out irrelevant logic, and rewrite the rest. That used to take about 45 minutes.

With Copilot, I wrote the component skeleton and the API URL, then prompted: "Add Zod validation for email and password, handle loading and error states, and show a toast on success." The first draft was 80% correct. I fixed two things:

1. The validation schema used `.email()` but did not trim whitespace first.
2. The error handler assumed every API error had a `message` field; some returned a plain string.

Total time: 12 minutes. I then wrote three unit tests by asking the AI to generate cases for missing fields, invalid email, and server 500 responses. It produced them in under two minutes. I ran them, fixed one false positive, and committed.

That workflow saved roughly 30 minutes on a single feature. Across a week, that is two to three hours reclaimed for architecture and debugging instead of typing.

## How I use AI for debugging

When I hit a stack trace I do not recognize, I paste the error and the surrounding function into the chat. I ask it to list the most likely causes, not to rewrite the code. It once pointed out that a Python script was crashing because a CSV file had a BOM character in the first header—a detail I would have missed scanning the trace manually.

I never paste API keys, database credentials, or customer data into the chat window. If the snippet contains secrets, I sanitize it first or use the local Ollama model so nothing leaves my machine.

## The honest trade-off

There is one cost I did not expect: my debugging intuition got rusty. For a few weeks, I caught myself pasting every error into AI before reading the stack trace myself. I stopped noticing patterns, like the difference between a timeout and a null reference, because I was outsourcing the pattern recognition.

I fixed it with a rule: I must read the full error message and attempt one manual fix before I open the chat window. AI is a force multiplier for understanding, not a substitute for it.

## Rules I follow

- Treat AI output as untrusted code until it passes my test suite.
- Never commit AI-generated code without reading it line by line.
- Use local models for anything behind an NDA or containing credentials.
- Keep the context window small; paste the relevant function, not the entire file.

AI does not replace knowing how systems work. It replaces the typing. The thinking is still mine.
