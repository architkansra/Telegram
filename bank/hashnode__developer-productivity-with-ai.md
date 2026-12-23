# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Trusting It Blindly

I treat AI like a fast junior developer who never sleeps, never gets bored, and occasionally invents an API that does not exist. That last part matters. The productivity gain does not come from letting it write everything. It comes from giving it boring, well-bounded work and then checking the result like a paranoid reviewer.

My baseline is simple: I build full-stack applications, mostly TypeScript on the frontend and Python or Node on the backend. Before I started using AI seriously, a typical feature took me six hours from branch creation to a clean pull request. Today that number is closer to three and a half hours. The difference is not magic. It is a repeatable workflow.

## Start With a Written Task, Not a Prompt

I do not open an AI chat and type "build user settings page." That produces a pile of plausible-looking code that ignores my actual architecture.

Instead, I write a tiny spec first:

- What the user can do
- Which routes or endpoints change
- Which tables or models are involved
- What the acceptance tests must prove
- What I am not changing

Then I feed that spec to the assistant. A good prompt looks like this:

> You are helping with an existing React + TypeScript app using our internal UI library. Add a "notification preferences" section to the settings page. Use the existing `useSettings` hook. Do not create new API clients. Return only the component and tests. Here is the spec...

The spec becomes a contract. When the model drifts, I can point back to it instead of arguing from memory.

## Use AI for Scaffolding, Not Decisions

The best use of AI in my day is generating the dull middle of a feature.

For example, if I need a new settings component, I ask for:

1. The component skeleton with props typed
2. Loading, empty, and error states
3. Form validation with the same library the rest of the app uses
4. Three tests: renders, submits valid data, handles server error

I still decide the data flow. I still choose where state lives. I still name things. The assistant fills in the mechanical parts while I keep the architecture in my head.

A concrete result: a form that used to take me 90 minutes now takes about 35 minutes. The remaining 20 minutes is review and cleanup, not generation.

## Let It Write Tests, Then Make Them Earn Their Keep

I use AI heavily for tests, but I do not accept tests that merely assert the code ran. I ask for tests that describe behavior.

Prompt pattern:

> Write tests for this function. Include edge cases for null input, empty arrays, duplicate IDs, and network failure. Do not mock the database unless necessary. If a test needs a mock, explain why.

Then I run them. If a generated test passes immediately, I am suspicious. A useful test should fail at least once while I am changing code. If it never fails, it is probably testing implementation details instead of behavior.

My coverage on touched files usually moves from around 55 percent to 75 percent after this step. Coverage is not the goal, but it is a useful signal that I actually exercised the branches.

## Refactoring Is Where AI Pays for Itself

Refactoring is tedious because it requires holding many constraints at once. AI is good at mechanical transformations when the instructions are precise.

I use it for:

- Renaming a concept across multiple files
- Converting callback-based code to async/await
- Extracting a pure function from a messy component
- Updating tests after an API rename

The trick is to make the change small. I never ask for "refactor the billing module." I ask for "extract `calculateProration` from `InvoiceService` into a pure function and update its tests." Small diffs are reviewable. Large diffs are fiction.

On a recent refactor of a payment helper, I changed 14 files in 40 minutes. Doing that by hand would have taken most of an afternoon. I still reviewed every hunk, but the typing was gone.

## Debugging With AI Requires a Different Posture

For debugging, I stop asking for fixes and start asking for hypotheses.

Instead of:

> Why is this failing?

I ask:

> Here is the failing test, the stack trace, and the relevant function. Give me three likely causes, ranked by probability. For each, tell me what evidence would confirm or rule it out.

This keeps me in control. AI is good at generating plausible explanations, but plausible is not the same as true. I want a short list of experiments, not a confident answer.

One habit that helps: I paste the minimal reproduction, not the whole app. If the bug needs 300 lines of context to make sense, I have not understood it well enough to use AI yet.

## Documentation and Commit Messages Are Low-Risk Wins

I use AI for the things
