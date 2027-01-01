# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend the first hour of every coding session writing the same boilerplate: API clients, form validation schemas, and basic test stubs. It was necessary work, but it left me tired before I reached the actual logic. I started integrating AI into my editor about two years ago, and it changed the ratio. I now write less glue code and spend more time deciding what the code should do.

Here is the workflow I use, the tools I rely on, and the one trade-off I still watch closely.

## My setup

I work primarily in VS Code and Cursor. I keep GitHub Copilot enabled for inline suggestions, and I use a separate chat window—either Claude or ChatGPT—for architecture decisions and refactoring prompts. My stack is usually TypeScript, React, and Node, but the principles apply to any language.

I do not let AI write production code autonomously. I treat it as a pair programmer who types fast but needs constant supervision.

## Step 1: Write the spec before the code

Before I open a new file, I write a short specification in plain language. I describe the inputs, outputs, error cases, and any third-party dependencies. I paste this into the AI chat and ask it to generate a project skeleton or a list of files I need to create.

Example prompt:

```
I am building a REST endpoint that accepts a CSV upload, validates each row against a schema, and inserts valid rows into a PostgreSQL table. Invalid rows should be logged to a separate error table. List the files I need, the libraries I should install, and the function signatures.
```

This takes two minutes and saves me from discovering halfway through that I forgot error handling or the wrong database driver.

## Step 2: Generate boilerplate, then edit aggressively

I ask Copilot to autocomplete repetitive structures while I type. For example, when I start writing a React form, I type the first field and let the tool suggest the rest of the form state, change handlers, and validation rules.

I never accept the suggestion wholesale. I read every line, rename variables to match my conventions, and remove imports I do not use. AI-generated code tends to be generic; my job is to make it specific to the domain.

## Step 3: Write tests first, let AI draft them

I write the test cases myself because I know the edge cases that matter. Then I paste the test file into the AI chat and ask it to generate the implementation that makes those tests pass.

Example:

```
Here are my Jest tests for a password strength validator. Write the validator function so all tests pass. Include checks for length, uppercase, lowercase, numbers, and special characters.
```

This flips the usual loop. Instead of writing code and then struggling to test it, I define correctness first and use AI to fill in the implementation.

## Step 4: Refactor with context

When a function grows beyond fifty lines, I paste it into the chat with a specific constraint:

```
Refactor this function to reduce nesting. Extract the validation logic into a separate pure function. Do not change the public API. Keep error messages identical.
```

I include the surrounding file or module when the refactor touches imports or shared types. Without that context, AI tends to invent variables or break the module boundary.

## Step 5: Debug with stack traces

When I hit an error I do not recognize, I copy the full stack trace and the relevant source files into the chat. I ask:

```
Explain what this error means in the context of this code. Suggest three likely causes, ordered from most to least probable.
```

I do not ask it to "fix the bug" directly. I want the hypotheses first. Once I pick a cause, I write the fix myself and verify it against the tests.

## A concrete example

Last month I needed
