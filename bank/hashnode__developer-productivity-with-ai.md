# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I started letting AI write the first draft of my boilerplate after I spent an entire afternoon typing the same REST controller pattern for the third time. That was the moment I stopped treating AI as a novelty and started treating it as a junior pair programmer who types fast but needs constant supervision.

Here is the workflow I have settled into, with the specific tools and numbers I actually track.

## 1. Inline autocomplete for repetitive code

I use an inline AI autocomplete tool inside my editor. When I start typing a function signature, it suggests the body. I accept maybe 40 percent of those suggestions, and I almost always edit them.

A concrete example: I was building a form validation module in TypeScript. Instead of writing every rule by hand, I typed the interface and let the AI suggest the validation logic. It produced about 60 lines. I deleted half, rewrote the error messages to match our design system, and kept the rest. What would have taken me 25 minutes took eight.

I do not let it write entire files unsupervised. I accept suggestions in small chunks, usually no more than ten lines at a time, because that is the limit at which I can still verify every line mentally.

## 2. Refactoring with a chat interface

For larger changes, I switch to an AI chat pane inside the IDE. I select a block of legacy code—usually 100 to 200 lines—and ask it to extract a service layer or rename inconsistent variables.

My standard prompt looks like this:

```
Refactor this function to separate data fetching from UI logic.
Keep the existing error handling. Return the diff so I can review it.
```

I never click "apply all." I review the diff hunk by hunk. If the AI renames a variable I intentionally kept for readability, I revert that hunk. If it introduces a dependency we do not use, I delete it.

One number I watch: if a refactor takes more than three review passes, I abandon the AI suggestion and do it manually. At that point, the AI is generating more noise than signal.

## 3. Debugging with context, not guesses

When I hit a stack trace I do not recognize, I copy the trace and the relevant source file into the AI chat. I ask for likely causes, not fixes.

```
Here is a stack trace and the three files involved. List the three most likely causes. Do not write code yet.
```

This forces me to read the AI's reasoning before I touch the codebase. If one of the causes points to a null check I missed, I write that check myself. I find that asking for explanations first keeps me from pasting code I do not understand.

## 4. Test generation as a starting point, not a finish line

I ask the AI to generate unit tests for a pure function I just wrote. It usually gets the happy path right and misses edge cases. I use its output as a skeleton, then I add the cases it forgot: empty inputs, null values, invalid types, and race conditions if applicable.

I have found that AI-written tests pass on my machine about 70 percent of the time on the first run. The other 30 percent fail because of mock paths or environment variables I did not tell it about. I treat that failure rate as a reminder that the tests are drafts, not documentation.

## The honest trade-off

The biggest risk is that I stop reading the code AI writes. When a bug appears in production and the stack trace points to a function I did not write myself, I realize I never fully understood the error handling the AI generated. I now have a rule: if I cannot explain a function in one sentence, I do not merge it, regardless of who typed the first draft.

AI has cut my time on
