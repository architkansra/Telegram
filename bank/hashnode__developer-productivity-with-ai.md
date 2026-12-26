# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to treat documentation as a bottleneck. When I joined a project with a poorly commented codebase, I spent my first week tracing data flows by hand, printing variables to the console, and guessing at edge cases. Now I use AI as a drafting partner, not a replacement for my own judgment. Here is the workflow that actually stuck.

## 1. I generate boilerplate, not architecture

When I start a new feature, I write a one-sentence comment describing what I need, then let the editor autocomplete the rest. For example, if I am adding an Express middleware that validates JSON Web Tokens, I write:

```
// Middleware to verify JWT and attach user payload to request object
```

The tool suggests the full implementation, including error handling and next() calls. I do not accept it blindly. I read every import, check that the library versions match our package.json, and rewrite the error messages to match our existing style.

This saves me roughly thirty to forty minutes per feature. The time I save goes into thinking about where the logic belongs in the domain layer, not into typing semicolons.

## 2. I ask AI to summarize legacy functions

When I encounter a 200-line function with no tests, I copy it into a chat window and ask two questions:

1. What does this function do, in plain English?
2. What edge cases or failure modes are not obvious from the code?

The model usually returns a bulleted summary and a list of potential nil-pointer issues or unhandled API responses. I treat that output as a hypothesis, not documentation. I verify the claims against the actual code and write a test for each edge case the model identifies.

Using this method, I cut my onboarding time on a legacy billing module from two full days to about four hours. The critical difference is that I still write the tests myself. If I let the model write the tests too, I end up with passing tests that assert the wrong behavior.

## 3. I use AI to write failing tests first

Before I implement a function, I describe its signature and expected inputs to the AI and ask it to generate Jest test cases. I paste those tests into my editor, run them, watch them fail, and then write the minimum code to make them pass.

For a recent utility that formats currency strings, the AI suggested twelve test cases covering negative values, zero, missing locale, and very large numbers. I kept eight and discarded four that tested behavior we do not support. Writing the tests manually would have taken me an hour; reviewing and pruning the AI's suggestions took ten minutes.

## 4. I debug by pasting stack traces and context

When an error appears in production, I copy the stack trace and the three files most likely involved into a chat window. I ask for the most likely causes and a suggested fix. The model often spots something I missed, like a missing null check or an incorrect HTTP status code.

I never apply the suggested fix directly. I reproduce the error locally first, then apply my own version of the fix. This extra step costs fifteen minutes, but it prevents me from deploying a patch that masks the symptom while leaving the root cause intact.

## The trade-off

The honest limitation is vigilance. AI tools frequently suggest APIs that do not exist, import paths that are wrong, or security patterns that are outdated. If I stop reviewing the output, I ship bugs faster than I ever could by hand. The productivity gain is real, but it comes with a tax: I must verify every import against documentation, every test against business requirements, and every fix against a local reproduction. Speed without verification is just technical debt with better autocomplete.

AI handles the typing. I still handle the architecture.
