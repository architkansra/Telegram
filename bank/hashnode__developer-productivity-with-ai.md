# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend forty minutes staring at a blank test file before writing a single assertion. Now I spend ten minutes reviewing AI-generated tests and thirty minutes fixing the ones that miss edge cases. The total time dropped, but the nature of the work changed.

Here is the workflow I have used across several projects.

## 1. Explain legacy code before touching it

When I open a file I did not write, I paste the function into an AI chat window and ask for a plain-language summary of inputs, outputs, and side effects. I do not trust the summary blindly. I compare it against the actual code and add a comment block with the verified behavior. This prevents me from refactoring based on a hallucinated contract.

## 2. Generate boilerplate, not architecture

I ask the assistant to produce scaffolding for repetitive structures: a standard Express route, a React form with validation, a SQL migration with indexes, or a Dockerfile for a Node service. I specify the exact stack and constraints in the prompt, such as "TypeScript, strict mode, no external validation libraries." I copy the output into my editor, then delete anything I do not need. I never let the AI design the folder structure or choose dependencies for me.

## 3. Write tests after the implementation

Once a function works, I paste it into the chat and request test cases for the happy path, one empty input, one null input, and one boundary value. I paste the generated tests into my test runner and execute them. Usually two or three fail because the AI misunderstood a constraint. I fix those failures manually. This catches logic gaps I would otherwise miss when writing tests from scratch.

## 4. Debug with error logs, not guesses

When a program crashes, I copy the full stack trace and the relevant source block into the chat. I ask for the three most likely causes and a fix for each. I apply the fix that matches my mental model of the bug, then run the reproduction case. If the suggested fix introduces a new dependency, I reject it and rewrite the patch myself.

## Concrete numbers

On a typical feature, I used to spend about two hours on boilerplate and tests. With this workflow, that block takes roughly forty-five minutes. The time I save goes into reviewing the AI output and writing integration tests that the assistant cannot generate because it does not see the full system.

## The trade-off

The honest limitation is that I now spend more time auditing code than writing it. AI suggestions look correct at a glance, but they often import a function that does not exist, use a deprecated method, or handle errors inconsistently. I review every suggestion line by line. If I skip that review, technical debt accumulates faster than the speed gain is worth.

## What I do not use it for

I do not ask the assistant to design database schemas, pick authentication libraries, or plan project structure. Those decisions require context about the team, the deployment environment, and long-term maintenance that a chat window does not have. I make those calls myself and use the assistant only for execution inside the boundaries I set.
