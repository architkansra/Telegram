# Developer productivity with AI

# AI Is My Pair Programmer, Not My Replacement

I inherited a billing module with no documentation and 12 nested if-statements. The original developer had left the company. I needed to add a new tax rule without breaking existing invoices. I opened the file, read the same block three times, and made no progress. Then I pasted the function into my editor’s AI chat and asked it to explain what the code actually does, line by line.

That changed how I work.

## 1. Use AI to explain unfamiliar code before you touch it

When I open a legacy file, I select the most confusing function and ask the AI to describe its side effects and edge cases. I do not ask it to rewrite anything yet. I just want a map.

Example prompt I use:
> Explain this function. List every variable it mutates, every external service it calls, and every condition that causes an early return.

The AI recently flagged a silent rounding error in a currency calculation that I would have missed during a manual read. I spent 15 minutes reviewing its explanation instead of two hours tracing variables by hand.

## 2. Generate boilerplate, then delete half of it

I let AI write the first draft of repetitive code: data transfer objects, validation schemas, and standard API controllers. I never accept the full output. I copy the generated code into a scratch file, keep the parts that match our project’s naming conventions, and delete the rest.

For a new endpoint, I ask:
> Generate a TypeScript interface for a payment webhook payload, including optional fields and JSDoc comments.

The output gives me a starting structure. I trim it to four fields instead of twelve. This cuts the time I spend typing boilerplate from about 20 minutes to under three minutes.

## 3. Debug by pasting the error, not the guess

When a test fails, I copy the full stack trace and the failing test into the AI chat. I ask it to suggest the three most likely causes, ranked by probability.

I do not ask it to fix the bug directly. I ask for hypotheses. Then I test each hypothesis in my local environment. This prevents me from going down a rabbit hole based on a wrong assumption.

One example: a `401 Unauthorized` error kept appearing in staging. The AI suggested an expired token, a missing header, and a clock-skew issue. I checked the headers first and found the missing authorization bearer token. Fix took five minutes.

## 4. Write tests with AI, but assert the behavior yourself

I use AI to generate unit test skeletons, especially for edge cases I tend to forget, like null inputs or empty arrays.

Prompt:
> Write five Jest test cases for this function, including happy path, null input, empty array, negative number, and very large number.

I review each test. If the AI invents a method that does not exist in our codebase, I delete that test and write it manually. AI-generated tests are a time-saver, not a replacement for understanding what the code should do.

## 5. Keep a personal snippet library for repeated prompts

I save my most useful prompts in a notes file so I do not rewrite them every time. My rotation includes:
- “Refactor this function to reduce cyclomatic complexity. Keep the same public interface.”
- “Convert this callback-based code to async/await.”
- “Add JSDoc comments to this file.”

Having these ready means I spend less time formatting my request and more time evaluating the result.

## The honest limitation

AI writes plausible-looking code that compiles and passes basic tests, but it often misses domain-specific rules. I once accepted a suggested refactor that removed a validation check because the AI did not know that check existed to satisfy a regional compliance rule. The code worked in development and failed in production. I never commit AI-generated code
