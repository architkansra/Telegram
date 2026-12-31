# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I once spent an entire afternoon debugging a regex that failed because of a single missing escape character. The bug was trivial; the cost was four hours and a missed dinner. That experience pushed me to treat AI not as a magic autocomplete, but as a deliberate part of my workflow—something I reach for at specific moments, with specific guardrails.

Here is the exact system I use on a typical feature build. It is not revolutionary, but it is repeatable, and it has cut my cycle time from rough idea to merged pull request by roughly half without increasing defect rates.

## The Three Places AI Earns Its Keep

### 1. Scaffolding the Boring Parts

When I start a new service, I do not want to hand-write the same Express middleware, error handlers, and Zod validation schemas for the fiftieth time. I open Cursor, select the folder, and prompt:

> "Generate a TypeScript Express route for `/users/:id` with Zod validation, a Prisma `findUnique`, and a standard 404/500 response shape. Match the patterns in `./routes/posts.ts`."

I get back 40 lines of code that are 90% correct. My job is to read it like a junior dev's PR: verify the imports, check that error codes match our convention (we use `ERR_USER_NOT_FOUND`, not generic messages), and confirm the Prisma call uses our shared client instance rather than instantiating a new one.

This step alone saves me about 30 minutes per new endpoint. The key is that I never accept the output blindly. I read every line before staging.

### 2. Explaining Errors I Do Not Understand

Stack traces from ORMs or build tools can be genuinely cryptic. When I hit a Prisma migration error I have never seen, I paste the full error plus the relevant schema into Claude and ask: "What are the three most likely causes, ordered by probability, and what is the cheapest way to verify each?"

I do not ask it to fix the code. I ask it to narrow the search space. In practice, this turns a 45-minute archaeology dig into a 5-minute verification. The AI is good at pattern matching across error messages; it is bad at knowing my specific migration history.

### 3. Rubber-Duck Refactoring

Before I refactor a function, I describe what it does and what I want to change in plain English to an AI chat. Half the time, explaining the problem reveals the solution before the AI responds. When it does respond, I treat its suggestion as a draft, not a verdict.

A concrete example: I had a 200-line `processOrder` function with nested conditionals for tax, shipping, and discounts. I asked for "a refactoring that extracts pure functions for tax calculation, shipping cost, and discount application, preserving exact behavior." The first pass was wrong—it reordered the discount application. But the *structure* was right, and fixing the order took ten minutes instead of an hour.

## The Workflow in Practice

Here is what a typical feature looks like end to end:

1. **Write the ticket in plain English.** I describe the user-facing behavior and acceptance criteria in a markdown file.
2. **Generate scaffolding.** Use AI for routes, types, and basic UI components. Review and commit.
3. **Implement the core logic by hand.** Business rules, state machines, and data transformations. I do not outsource reasoning.
4. **Use AI to expand test cases.** After I write the happy path, I ask: "What edge cases am I missing for this function?" I usually get 3-4 cases I had not considered.
5. **Manual review before PR.** I read the diff line by line. If I cannot explain a line, I rewrite it or delete it.

## The Numbers

On my last three projects (a Next.js SaaS dashboard, a Node API, and a React Native internal tool), this workflow produced:

- **PR cycle time:** dropped from ~2.5 days to ~1.2 days
- **First-review approval rate:** rose from ~40% to ~65%
- **Post-merge bugs:** roughly unchanged (I track this; AI did not make code worse, but it did not magically make it better either)

The gain came mostly from eliminating boilerplate and accelerating debugging, not from AI writing complex logic.

## The Honest Limitation

AI is confident about things it does not know. It will invent package methods that do not exist, hallucinate API signatures, and write security-sensitive code (auth checks, SQL, crypto) that looks plausible but is subtly wrong. My rule: **AI never writes security-critical code, never writes database migrations without manual review, and never ships without tests I understand.**

I also do not use AI for anything where I cannot verify the output. If I cannot read and explain the generated code in plain English, I do not merge it.

## Tools I Actually Use

- **Cursor** for in-editor scaffolding and refactoring drafts
- **Claude** for error explanation and architecture discussion
- **GitHub Copilot** for inline completion of obvious patterns (imports, type definitions, repetitive JSX)
- **ChatGPT** for writing commit messages and PR descriptions from a diff

I do not use AI for writing tests that I do not understand, for generating database schemas
