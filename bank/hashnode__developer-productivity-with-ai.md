# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I spent an entire afternoon writing a CSV import parser by hand. The next time I needed one, I described the edge cases to an AI assistant and had a working version in ten minutes. That was the moment I stopped treating AI as a novelty and started treating it as part of my development environment.

Here is how I actually use it, with the numbers and trade-offs I have encountered.

## 1. Boilerplate and scaffolding

When I start a new feature, I rarely write the first twenty lines from scratch anymore. I describe the interface I want and let the AI generate the skeleton.

For example, when I need a new Express route handler, I paste this kind of prompt:

```
Create an Express POST route at /webhooks/stripe that:
- Verifies the Stripe signature header
- Parses the request body as raw text
- Logs the event type to a file
- Returns 200 immediately
- Uses TypeScript and the zod schema validation library
```

The AI returns a complete route handler, middleware setup, and validation schema in under a minute. I still review every line, but I skip the tedious part of wiring up `req`, `res`, and `next` correctly. Tasks that used to take fifteen minutes now take two.

I apply the same pattern to React components, SQL migrations, and Dockerfiles. The key is being specific about constraints—naming conventions, error handling style, and library preferences—so the output fits the project instead of fighting it.

## 2. Debugging stack traces and obscure errors

When I hit a stack trace I do not recognize, I copy the error message and the surrounding twenty lines of code into the chat window.

```
Exception in thread "main" java.lang.NullPointerException
    at com.example.UserService.getUser(UserService.java:42)
```

The AI usually spots the obvious cause: a missing null check, a misconfigured dependency, or a variable that was never initialized. I have used this to resolve `401 Unauthorized` responses from APIs, `ModuleNotFoundError` in Python, and hydration mismatches in Next.js.

On average, this cuts my debugging time roughly in half. The catch is that I never paste production secrets, API keys, or customer data into the prompt. I sanitize the snippet first.

## 3. Writing tests faster

Writing tests is the part of my workflow I used to defer. AI changed that by generating the initial test cases.

I had a JavaScript function that calculated order totals:

```javascript
function calculateTotal(items, taxRate) {
  const subtotal = items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  return subtotal + (subtotal * taxRate);
}
```

I asked for Jest tests covering:
- An empty cart
- A tax rate of zero
- Floating-point rounding with multiple items
- Negative quantities (should throw)

The AI produced twelve test cases in under three minutes. I reviewed them, adjusted the assertions to match my business rules, and added them to the suite. I still write the complex integration tests by hand, but the repetitive unit tests no longer block me.

## 4. Explaining unfamiliar codebases

Joining a new project or returning to old code often means reading hundreds of lines before I understand the data flow. I paste a single function or class into the AI and ask:

- What does this function do?
- What are the side effects?
- What could go wrong if the input is null?

This gives me a starting point. I do not trust the explanation blindly—I verify it against the actual code and the test suite—but it saves me from staring at a blank screen for an hour.

## 5. Documentation and commit messages

I use AI to draft README sections, inline JSD
