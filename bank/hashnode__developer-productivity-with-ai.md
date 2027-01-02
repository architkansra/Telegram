# Developer productivity with AI

# AI in My Daily Developer Workflow

I keep a side panel open in my editor while I write code. It is not a replacement for thinking; it is a filter for the parts of programming that repeat. Over the last year I have moved from treating AI as a curiosity to treating it as a specific tool in a specific part of my workflow. Here is how I use it, what I measure, and where I stop.

## 1. Boilerplate and Scaffolding

When I start a new feature, I write the interface first. Then I ask the AI to generate the implementation skeleton based on that interface.

Example: I define a TypeScript interface for a payment provider.

```typescript
interface PaymentProvider {
  initialize(config: ProviderConfig): Promise<void>;
  charge(amount: number, currency: string): Promise<Transaction>;
  refund(transactionId: string): Promise<boolean>;
}
```

I paste that into the chat pane and ask for a Stripe implementation. The AI returns a class with method signatures, error handling, and environment variable checks. I review it line by line. What used to take me forty minutes of copying from documentation now takes about five minutes of review.

I do not accept the output blindly. I run the type checker immediately. If the AI invents a method name that does not exist in the SDK, I catch it before I write a single test.

## 2. Explaining Legacy Code

I work with codebases that contain functions written before I joined the team. Some of them are two hundred lines long with no comments and three nested conditionals.

Instead of stepping through the debugger for an hour, I copy the function into the chat and ask for a plain-language explanation of the control flow. The AI returns a bullet list:

- Input validation happens at lines 12 through 18.
- The loop at line 22 retries up to three times on network failure.
- Line 35 mutates the original array instead of returning a copy.

I verify each bullet against the source. If the AI misreads a variable name, I correct it in my notes. This process turns opaque code into a map I can annotate.

## 3. Generating Tests

I write tests for the happy path and one error case myself. Then I ask the AI to generate edge cases.

For a function that calculates shipping cost based on weight and destination, I ask for:

- Zero weight
- Negative weight
- Weight above the maximum limit
- Unsupported country code
- Concurrent requests with the same payload

The AI produces a test file. I run it. Usually two or three of the generated tests fail because they assume behavior I did not specify. I fix those failures and keep the rest. My test suite grows faster, and I spend less time inventing edge cases from scratch.

I measure this loosely: a feature that previously required two hours of test writing now takes about forty-five minutes, including review of AI-generated tests.

## 4. Refactoring and Code Review

Before I open a pull request, I paste the diff into the chat and ask for three things:

1. Identify variables with unclear names.
2. Suggest one extraction that reduces nesting.
3. Flag any obvious security issues, such as hardcoded secrets or unsanitized database inputs.

The AI often suggests extracting a long conditional into a named function. I apply the suggestion if it makes the code easier to read. I ignore suggestions that add abstraction for abstraction's sake.

During actual code review, I use the same lens on teammates' code. AI does not review for me; it gives me a second pass before I ask a human to look.

## 5. My Repeatable Steps

When I sit down to work on a ticket, I follow this order:

1. Write the interface or API contract first.
2. Ask the AI for an implementation draft based on that
