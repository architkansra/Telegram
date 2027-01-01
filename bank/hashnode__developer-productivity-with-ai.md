# Developer productivity with AI

# How I Use AI to Ship Code Faster

I used to spend mornings writing the same boilerplate: repository interfaces, DTO mappings, and basic unit tests. The logic was simple, but the typing was slow. Now I start most files with a comment describing what I want, let an AI coding assistant suggest the implementation, and spend my time reviewing and refining instead of typing from scratch.

Here is the workflow I actually use.

## 1. Start with intent, not code

Before I touch the editor, I write a plain-language comment at the top of the file describing the function's purpose, inputs, and expected outputs. For example:

```
// Create a subscription record, validate the plan ID against Stripe,
// and return a 409 if the user already has an active subscription.
```

This forces me to think through edge cases before any code exists. The AI then generates a first draft based on that comment. I treat the output as a rough prototype, not a finished feature.

## 2. Generate, then break

I ask the assistant to write the implementation, then immediately write a test that tries to break it. If the AI suggests a function that processes payments, I write a test with an expired card, a missing webhook signature, and a concurrent request. Most of the time, the first AI draft fails at least one of these. I fix the failures by hand before moving on.

## 3. Refactor the names, not just the logic

AI-generated code usually works, but the variable names are generic (`data`, `res`, `item`). I spend five minutes renaming everything to match my domain language. `data` becomes `subscriptionPayload`, `res` becomes `stripeResponse`. This step takes longer than accepting the code, but it is what makes the diff reviewable by my teammates.

## 4. Keep the context window small

I do not paste an entire codebase into a chat window. I give the assistant the relevant interface, the model definition, and the function I am working on. Too much context produces hallucinated imports and nonexistent utility functions. A tight prompt returns code that compiles on the first try.

## 5. Automate the boring tests, write the critical ones by hand

For standard CRUD operations, I let the AI generate the full test suite. It handles happy paths, validation errors, and not-found cases quickly. For business logic—pricing calculations, permission checks, state transitions—I write the tests myself. AI tends to miss the subtle rules that actually matter.

## The numbers I see

Writing a standard service layer with repository, validator, and controller used to take me about forty minutes. With this workflow, I get to a passing test suite in roughly twelve to fifteen minutes. The time I save goes into reading the generated code line by line, not into shipping faster without review.

## The honest limitation

AI writes plausible code with subtle bugs. It will import a library that does not exist, use a deprecated method, or handle an error by swallowing it silently. I still review every suggested line as if a junior developer wrote it. The productivity gain is real, but it comes with a permanent review tax. If I stop reading the output, the bugs ship with it.

## Bottom line

I use AI to remove the typing, not the thinking. The assistant drafts the structure; I supply the judgment, the edge cases, and the names that make the code maintainable. That division of labor is what actually moves the needle on shipping speed.
