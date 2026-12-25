# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Things

I was stuck on a data migration script for two hours. The logic was simple: map legacy user records to a new schema, validate email formats, and flag duplicates. I wrote the first version by hand, then fed it to an AI coding assistant to review. It caught three edge cases I missed and rewrote the validation block in about twenty seconds.

That moment changed how I work. I do not let AI write production code unsupervised, but I do use it as a force multiplier for the repetitive parts of development. Here is the system I use, the tools I trust, and where I draw the line.

## The tools in my stack

I keep three tools in regular rotation, each for a specific job:

- **GitHub Copilot** for inline autocomplete. It suggests about 40 percent of the boilerplate I write, especially for API controllers, React components, and SQL queries.
- **Cursor** (or VS Code with the Continue extension) for chat-based refactoring. I highlight a block of code and ask it to extract a method, add types, or convert a callback to async/await.
- **Ollama** running a local model when I work on proprietary or financial code. I do not send client data to cloud models, so I run a 7B parameter code model on my machine for private repositories.

## My daily workflow

I follow the same sequence for almost every feature:

1. **Write a failing test first.** I define the expected input and output before asking AI for anything. This gives me an objective check for whether the generated code actually works.
2. **Prompt with context, not just a task.** Instead of "write a login function," I paste the existing auth schema, the error-handling pattern used elsewhere in the project, and the specific library versions. The more context I give, the less I have to fix later.
3. **Accept, reject, or rewrite.** I never copy-paste AI output directly into a commit. I review every suggestion line by line, run the test suite, and then decide.
4. **Ask for the explanation.** If AI suggests a regex or a complex database query, I ask it to explain why it chose that approach. If I cannot understand the explanation, I do not merge it.

## Prompting patterns that work

The prompts that save me the most time follow a consistent structure:

- **Role:** "You are a senior backend engineer working in Python."
- **Constraint:** "Use only the standard library and SQLAlchemy 2.0. No external packages."
- **Example:** "Here is how we handle similar validation in `auth.py`..."
- **Output:** "Return only the function body. Do not include imports."

Example prompt I use regularly:

```
Refactor this function to use early returns instead of nested if statements.
Keep error messages identical. Add type hints. Do not change the function signature.
```

This pattern cuts my refactoring time from twenty minutes to about two minutes per function.

## Where I save the most time

- **Boilerplate:** AI generates CRUD endpoints, DTOs, and form validation schemas in seconds. I estimate it saves me 15 to 20 minutes per day on repetitive code.
- **Tests:** I feed a function to the AI and ask for edge-case unit tests. It often suggests inputs I would not have thought of, like empty strings, null values, and extreme date ranges.
- **Documentation:** I paste a complex function and ask for a README snippet or JSDoc comments. It is rarely perfect, but it gives me a starting point I can edit in five minutes instead of writing from scratch.

## The honest limitation

AI is confidently wrong about APIs and library versions more often than I would like. It will invent method names, hallucinate configuration flags
