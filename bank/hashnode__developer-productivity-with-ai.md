# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend hours writing the same authentication boilerplate for every new project. Now I start with a prompt, but I treat the output like a junior pull request: useful, but never merged without review.

Here is the workflow I have settled on, the tools I actually use, and the one trade-off I keep in mind.

## My AI-Assisted Development Loop

I break my work into four repeatable steps. Each step has a specific tool and a hard boundary.

### 1. Generate scaffolding, not architecture

When I spin up a new service, I ask the AI to generate the repetitive parts: route handlers, DTOs, validation schemas, and basic error handling.

Example prompt pattern:

```
Generate a Node.js Express route handler for POST /invoices.
Include input validation with Zod, a service-layer call to createInvoice,
and standardized error responses. Use TypeScript strict mode.
```

I copy the result into a scratch file, then manually wire it into the project structure. I never let AI decide folder organization or dependency injection patterns. That saves me roughly 30 to 45 minutes of boilerplate per feature, but I still write the integration points myself.

### 2. Explain legacy code before touching it

When I inherit a function I did not write, I paste it into the chat and ask for a line-by-line business-logic mapping.

```
Explain what this function does in plain English. Identify side effects,
edge cases, and any unclear variable names.
```

This is most helpful with 150- to 300-line utilities. I use it to build a mental model, then I close the chat and read the original source again to verify the explanation. AI summaries can omit subtle error handling that matters in production.

### 3. Write tests first, then ask for implementation

I write the test cases by hand because tests define my requirements. Once the tests are failing, I paste them into the AI and ask for a minimal implementation that makes them pass.

Tool stack I rotate through:
- GitHub Copilot for inline completions inside the editor
- Cursor for multi-file refactoring and context-aware edits
- ChatGPT or Claude for architectural questions and test generation
- Obsidian for saving reusable prompt templates

I keep a note titled "Prompt Templates" with entries like "Refactor for readability" and "Add JSDoc comments" so I do not rewrite instructions from scratch.

### 4. Review AI output like a pull request

I treat every AI-generated block as untrusted code. Before I save it, I check:
- Does it import packages that exist in my lockfile?
- Are error paths handled, or does it assume success?
- Does it log sensitive data?

If I cannot answer those questions, I do not merge it.

## One Honest Limitation

AI confidently invents APIs that do not exist. I once spent forty minutes debugging an import error before realizing the method name was hallucinated. Because of that, I never accept AI suggestions for unfamiliar libraries without checking the official documentation first. The speed gain is real, but it disappears if I stop verifying imports and type signatures.

## What I Do Not Use AI For

I do not use it to design system boundaries, choose database schemas, or write security-critical authentication logic from scratch. Those decisions require context about my infra, my team, and my threat model that a chat window does not have.

If you are starting out, pick one repetitive task—writing tests, generating boilerplate, or explaining legacy functions—and offload only that piece. Expand from there once you trust the output.
