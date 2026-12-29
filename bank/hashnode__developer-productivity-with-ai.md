# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend entire afternoons writing the same boilerplate: validation schemas, repetitive CRUD routes, and basic unit tests that checked the obvious paths. My code worked, but I was slow. I started integrating AI into my daily workflow about two years ago, and the change wasn't a sudden leap. It was a series of small substitutions that added up to shipping features in half the time.

Here is the system I use, the tools I reach for, and the one trade-off I accept.

## The workflow

I do not treat AI as a replacement for thinking. I treat it as a pair programmer who types fast and never gets tired of writing test fixtures. My process breaks down into four repeatable steps.

### Step 1: Generate the skeleton, then fill the edges

When I start a new module, I prompt for the structure rather than the final implementation. For a TypeScript Express route, I paste this into Copilot:

```
Create a POST /invoices route handler with Zod validation. 
The body needs customerId (string), lineItems (array of {sku, quantity, unitPrice}), 
and paymentMethod (enum: card, bank_transfer). Return 201 with the created invoice 
or 400 with validation errors.
```

The output gives me about 60 lines of code. I review it, adjust the error handling to match my project's standards, and delete anything I do not need. Writing that skeleton by hand used to take me 25 minutes. With AI, it takes three minutes of prompting and five minutes of review.

### Step 2: Refactor in batches, not line by line

I used to refactor one function at a time. Now I select a block of 100 to 200 lines and ask the AI to extract pure functions, add types, and write accompanying tests.

Example: I had a 140-line function that parsed CSV uploads, normalized dates, and wrote to a database. I selected the whole block and asked:

```
Refactor this into three pure functions with TypeScript types. 
Add Jest tests for the happy path and three edge cases: empty file, 
malformed date, and missing required column.
```

The AI returned the refactored code and 12 test cases. I ran the test suite. Nine passed immediately. Three failed because of a date format I had not mentioned in the prompt. I fixed the prompt, regenerated, and moved on. Total time: 18 minutes. Doing that refactor manually would have taken me close to two hours.

### Step 3: Debug with context, not guesses

When I hit a stack trace I do not recognize, I copy the trace and the relevant source file into a chat window. I do not paste my entire codebase—just the file where the error originates and the three files it calls.

I ask:

```
Here is a stack trace and the relevant source file. 
What are the three most likely causes of this null reference, 
and how would you test each one?
```

The AI usually surfaces a cause I missed, such as a race condition in an async callback or an unhandled undefined property from an API response. Last month, this cut a debugging session from an estimated 45 minutes down to eight minutes. The fix was a single optional chaining operator.

### Step 4: Write tests I would otherwise skip

I am honest: I used to skip edge-case tests because they felt tedious. AI removes the tedium. I give it a function and ask for boundary cases.

For a function that calculates shipping costs based on weight and destination, I ask for tests at:
- zero weight
- maximum allowed weight
- international vs domestic
- missing destination code

The AI generates the
