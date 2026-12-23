# Developer productivity with AI

# My AI-Assisted Developer Workflow

I once spent an entire afternoon writing boilerplate for a new API endpoint. Now I do that same work in minutes. The difference is not that I type faster. It is that I stopped doing the repetitive parts by hand.

## The setup

I use three things daily:

- An AI pair programmer inside my editor for inline suggestions.
- A chat window for explaining unfamiliar code and drafting architecture.
- A saved prompt template for generating unit tests.

I do not pay for enterprise tiers. The free or standard individual plans handle everything I describe here.

## Step 1: Generate the skeleton, not the logic

When I start a new feature, I write the interface first. Then I ask the AI to fill in the implementation based on that interface.

Example:

```typescript
export function calculateShippingRate(
  weightKg: number,
  destinationCountry: string,
  isExpress: boolean,
): Promise<ShippingRate>
```

I paste that into the chat and ask for a stub implementation. The AI returns a function with the correct signature, placeholder logic, and JSDoc comments. I replace the placeholders with real business rules. This saves me from typing the same function signature three times across the interface, implementation, and types file.

## Step 2: Write tests before the edge cases occur

I used to skip edge-case tests because writing them felt tedious. Now I feed the AI a function and ask for ten test cases, including invalid inputs and boundary values.

Input:
```
function formatCurrency(amount: number, locale: string): string
```

Prompt:
```
Write Jest test cases for this function. Include negative numbers, zero, very large numbers, and an invalid locale string.
```

The AI returns a test block. I review it, delete any cases that do not apply to my domain, and run the suite. A task that used to take twenty minutes now takes two minutes of review.

## Step 3: Refactor with context, not guesswork

When I inherit a 400-line function with unclear variable names, I paste it into the chat and ask for a refactor that preserves behavior. I specifically request that the AI not change the public API.

The AI often suggests extracting helper functions and renaming variables. I accept the suggestions that make sense and reject the ones that obscure the original logic. I treat the AI output as a junior developer's draft: useful, but not ready to merge without review.

## Numbers I track

I do not keep formal metrics, but I can point to repeatable patterns:

- Boilerplate API endpoints: reduced from roughly one hour to fifteen minutes.
- Unit test generation: reduced from twenty minutes to two minutes.
- Legacy function explanation: reduced from forty-five minutes to ten minutes.

The common factor is that the AI handles the volume, and I handle the correctness.

## The honest trade-off

AI writes confident, plausible code that is sometimes subtly wrong. It will invent method names, use deprecated parameters, or import libraries that do not exist in my project. I have merged broken code because I trusted a suggestion too far. Now I treat every AI-generated line as untrusted until it passes my test suite and my own read-through. The time I save on typing is partially offset by the time I spend reviewing.

## What I do not use AI for

I do not ask it to design system architecture from scratch. I do not let it choose database schemas or security boundaries without my input. Those decisions require context about my users, my infrastructure, and my constraints that a chat window does not have.

If you want to start, pick one repetitive task you do weekly—writing tests, writing boilerplate, or writing SQL migrations—and offload the first draft to an AI tool. Keep the review step strictly manual. That single change will change how fast you ship.
