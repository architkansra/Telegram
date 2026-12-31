# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

The first time I let an AI write a production function, it invented a database table that did not exist. The code compiled, the tests passed locally, and the deployment failed ten minutes later with a migration error. I learned that AI is a force multiplier for typing speed, not a substitute for understanding the system.

Here is the workflow I use, the tools in my stack, and the one trade-off I accept every day.

## My setup

I write most of my code in VS Code with two AI sources running side by side:

- **GitHub Copilot Chat** for inline suggestions and explanations inside the editor.
- **Ollama** running a local code model for snippets I do not want sent to a cloud API, especially when I am working with proprietary authentication logic or internal API schemas.

I do not let either tool write directly to a file without a human in the loop. The AI proposes; I review, test, and commit.

## The workflow I follow

### Step 1: Define the contract before asking for code

Before I open the chat panel, I write the interface, type signature, or database schema by hand. If I am adding a new endpoint, I write the route path, the request shape, and the expected response first. This gives the AI a target to aim at instead of letting it guess the domain model.

Example: I recently needed a function that normalizes incoming webhook payloads from three different payment providers. I wrote the TypeScript interface first:

```typescript
interface NormalizedPayment {
  provider: 'stripe' | 'paypal' | 'square';
  amountCents: number;
  currency: string;
  status: 'pending' | 'completed' | 'failed';
  externalId: string;
}
```

Only then did I ask the AI to implement the mapper.

### Step 2: Ask for implementation against the contract

I paste the interface into the chat and ask for a function that transforms raw provider JSON into `NormalizedPayment`. I specify error handling up front: unknown providers should throw, missing required fields should throw, and numeric strings should be coerced safely.

The AI returned about 45 lines of TypeScript. I kept 32. The rest assumed fields existed that the real payloads sometimes omit, so I added guard clauses and re-ran the type checker.

### Step 3: Write tests first, then verify

I write three test cases before I accept the code:

1. Happy path for each provider.
2. Missing required field throws a validation error.
3. Unknown provider throws an unsupported provider error.

If the AI-generated code passes all three, I move it into the feature branch. If not, I paste the failing test output back into the chat and ask for a fix. Usually one or two iterations are enough.

### Step 4: Refactor manually

AI output tends to be verbose. It likes nested conditionals and redundant null checks. After the tests pass, I rewrite the block in my own style, usually cutting the line count by 20 to 30 percent. The AI got me to a working draft; I make it maintainable.

## Concrete numbers from my work

- Writing a standard CRUD endpoint with validation, service layer, and repository used to take me about 45 minutes. With AI drafting the boilerplate and me writing the tests, it takes roughly 12 minutes.
- A complex regular expression for slug validation that had me stuck for 20 minutes was solved in under two minutes after I pasted the failing test case into the chat.
- Explaining an unfamiliar legacy codebase to myself: I highlight a 60-line function, ask the AI to summarize its side effects, and read the summary in about 30 seconds instead of tracing the logic manually for ten minutes.

These are averages across
