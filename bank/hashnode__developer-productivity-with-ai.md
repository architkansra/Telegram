# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I start most mornings by pasting a function I do not understand into a chat window and asking what it does. Not because I cannot read the code, but because reading it takes forty minutes while an explanation takes forty seconds. Over the last few years, I have built a repeatable workflow around that exchange. It does not replace my judgment, but it removes the slow parts of my day.

Here is how I use AI in actual development work, with the numbers I have observed and the one trade-off I cannot ignore.

## 1. I explain unfamiliar code before I touch it

When I inherit a module with no documentation, I copy fifty to one hundred lines into a chat window and ask three specific questions:

- What are the side effects of this function?
- Which variables change state?
- What would break if I removed this conditional block?

I do not paste entire files. Large context windows invite noise. Small, bounded snippets give me answers I can verify. A recent investigation into a legacy report generator took eight minutes with this method instead of the forty-five minutes I would have spent tracing variables by hand.

After the explanation, I write a failing test that captures the current behavior. Then I refactor. The AI writes the first draft of the test; I correct the assertions.

## 2. I generate boilerplate, not architecture

I use AI for the mechanical parts of coding: converting a CSV schema into TypeScript interfaces, writing Jest test scaffolding, or converting a SQL query into a repository method.

Example prompt pattern:

> Write a Python function that reads a JSON config file, validates that these three keys exist, and returns a dataclass. Raise a descriptive error if validation fails.

It produces about twenty lines of code in under ten seconds. I spend the next two minutes checking the import paths and adjusting the error messages to match my project’s style. The time saved is real, but only because I already know what the final shape should be. AI is bad at deciding architecture. It is good at filling in the skeleton once I have decided the posture.

## 3. I debug stack traces by pasting the error and the surrounding code

When an exception appears in production logs, I copy the stack trace and the ten lines above and below the failing call into a chat window. I ask:

> What are the three most likely causes of this error, and how would I test each one?

The model usually suggests a null reference, a type mismatch, or a missing environment variable. I check those hypotheses in order. This cuts my debugging loop from context-switching between logs, editor, and documentation to a single verification step.

I never paste API keys, customer data, or internal credentials into the prompt. I sanitize the stack trace first.

## 4. I write commit messages and changelog entries last

Before I commit, I run a diff through the model and ask for a conventional commit message:

> Here is a git diff. Write a commit message in conventional commits format. Keep the subject line under fifty characters.

It gets the tone right about eighty percent of the time. I edit the rest. This is one of the lowest-stakes uses, and it saves me from staring at a blank commit message for three minutes trying to sound professional.

## The honest limitation

AI writes code that looks correct but does the wrong thing. It confidently imports functions that do not exist in my version of a library, assumes environment variables I never set, and handles edge cases by ignoring them. I treat every suggestion as a draft that requires a human review. If I cannot explain why the AI-generated code works, I do not merge it.

The productivity gain comes from offloading the routine work—explanation, scaffolding, and formatting—so I can spend my attention on the decisions that actually matter.
