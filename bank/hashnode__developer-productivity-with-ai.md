# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend hours writing the same CRUD endpoints, mapping database rows to DTOs, and naming test files. Now I start most features by describing the behavior in a comment block and letting an autocomplete tool fill the first draft. My setup is simple: VS Code with GitHub Copilot, Cursor for large refactors, and Claude when I need to reason through architecture. The result is not magic, but it is repeatable.

Here is the workflow I follow.

## Generate boilerplate from intent

When I start a new service endpoint, I write a comment describing the contract:

```typescript
// POST /orders
// Body: { customerId: string, items: [{ productId: string, qty: number }] }
// Response: { orderId: string, status: string }
// Validates customer exists, reserves inventory, and returns 409 on conflict
```

Copilot usually generates the handler, validation schema, and repository call within seconds. I then spend five minutes adjusting error messages and removing unused imports. What used to take forty-five minutes of typing and folder navigation now takes eight minutes, and most of that time is spent reading rather than writing.

## Refactor legacy code in chunks

I do not paste entire files into a chat window and hope for the best. Instead, I select a single function—usually one with deep nesting or duplicated conditionals—and ask Cursor to extract it into smaller, named functions. A recent example turned a 200-line order-validation function into four functions of thirty lines each. The diff was clean enough to review in under ten minutes.

The key is scope. I refactor one responsibility at a time and run the existing test suite after every change. If the tests fail, I revert the AI suggestion and do it manually.

## Write tests after the implementation

I write the feature first, then prompt the AI to generate unit tests for the happy path and two failure cases. For a payment calculator with discount logic, it produced ten test cases in three minutes. I delete the ones that test obvious framework behavior and keep the ones that exercise edge cases like negative quantities or expired coupons.

This step catches regressions, but I treat AI-generated tests as a first draft. I rewrite assertions that read like documentation instead of verification.

## Explain errors using stack traces, not guesses

When a service throws a 500, I copy the stack trace and the surrounding ten lines of code into Claude and ask for likely causes. It often points to a null reference or a missing environment variable that I overlooked. I do not apply its fix directly; I use it as a hypothesis and verify it in a local debugger.

## My honest limitation

The trade-off is that AI-written code often passes linting and peer review but hides edge-case bugs that surface only under load. Because the code looks correct and reads naturally, I am less likely to question it during review. To compensate, I now spend more time writing integration tests than I did before, and I never merge AI-generated authentication or payment logic without stepping through it line by line.

AI handles the typing. I still own the architecture.
