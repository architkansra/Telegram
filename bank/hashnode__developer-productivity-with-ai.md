# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend the first hour of most workdays writing the same boilerplate: API clients, form validation schemas, database migrations, and repetitive unit tests. It was necessary work, but it drained my focus before I ever touched the actual feature logic.

Now I treat AI as a pair programmer who never gets tired of typing, but who occasionally makes things up. Here is the workflow I have settled on, the numbers I track, and the one trade-off I watch closely.

## The tools in my rotation

I do not rely on a single tool. I use different ones for different jobs:

- **GitHub Copilot** for inline autocomplete inside my editor. It handles imports, repetitive property mappings, and standard error-handling blocks.
- **Cursor** for large refactors. I highlight a file and ask it to extract a component, rename a module across ten files, or convert a class component to hooks.
- **Claude** for architecture discussions. I paste a rough idea for a service boundary and ask it to poke holes in the design.
- **A local model** for anything touching proprietary or customer data. I never paste production secrets or user PII into a cloud chat interface.

## My daily workflow

### Step 1: Write the test first, then ask AI to implement

I start with a failing test. Then I open the chat panel and paste the test file, asking the AI to write the minimum implementation needed to make it pass.

Example prompt:
> Make this test pass. Use only the standard library and the dependencies already in package.json. Do not add new frameworks.

This keeps me in a test-driven loop. The AI writes the function, I run the test, and if it fails, I paste the error back in. Usually we converge in two or three turns.

### Step 2: Debug by feeding stack traces directly

When an exception hits, I copy the full stack trace and the relevant source file into the chat. I ask:
> Explain the likely root cause and suggest a fix. Point out any assumptions you are making about the environment.

I do not copy-paste the suggested fix directly into production. I read it, compare it against the language documentation, and apply it manually. This forces me to understand *why* the change works instead of blindly accepting it.

### Step 3: Generate the boring surrounding text

AI is strong at the structural glue around code. I use it for:
- Commit messages that follow conventional commits format.
- Pull request descriptions that summarize changes and list manual testing steps.
- README sections for internal tools.
- JSDoc or docstring generation for public functions.

This saves me roughly fifteen to twenty minutes per feature, and it keeps my documentation consistent.

### Step 4: Document legacy code before touching it

When I inherit a module with no comments, I feed the file to the AI and ask for a plain-language summary of inputs, outputs, and side effects. I verify the summary against the actual code, then use it as a starting point for my own documentation. I never publish AI-generated documentation without reading it line by line.

## What the numbers look like

I track my time loosely, not with a stopwatch, but with enough consistency to see patterns:

- **Boilerplate API client:** dropped from roughly 45 minutes to about 10 minutes.
- **Debugging a null reference in a data pipeline:** dropped from about two hours to roughly 25 minutes.
- **Pull request review time:** down by approximately 40%, mostly because the AI-generated description makes the changes easier to scan.
- **AI-written code ratio:** I try to keep AI-generated lines under 30 percent of any new feature. The core business logic, state transitions, and security checks are always written by me.

## The honest limitation

AI confidently invents things
