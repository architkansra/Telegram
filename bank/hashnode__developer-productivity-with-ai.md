# Developer productivity with AI

# My AI-Assisted Developer Workflow: Steps and Real Numbers

I stopped measuring my productivity by lines of code a long time ago. Now I measure it by how quickly I can move from a blank file to a deployed feature without introducing regressions. AI tools changed that speed for me, but not in the way most tutorials describe.

Here is the workflow I actually use, with the tools, steps, and numbers attached.

## 1. Scaffolding New Features

I start every feature by writing a comment that describes the interface I want.

```typescript
// POST /api/invoices
// Body: { customerId: string, lineItems: [{ description: string, amount: number }] }
// Returns: { invoiceId: string, total: number, status: string }
```

I let an AI pair programmer (GitHub Copilot or Cursor, depending on the project) generate the route handler, validation, and service call. I never paste the suggestion directly into the repository. I read it, rename variables to match my codebase conventions, and delete anything I do not need.

Before AI, writing a new API endpoint with validation and error handling took me about 45 minutes. With this step, I am usually down to 12 minutes. The time saved is not in typing; it is in not having to remember argument order for database query builders or the exact shape of my framework’s response object.

## 2. Debugging Stack Traces

When a service throws an error in staging, I copy the full stack trace into a chat window (ChatGPT, Claude, or the same local model I run with Ollama). I strip out API keys, internal hostnames, and customer IDs first. Then I ask:

> What are the most likely causes of this error, ranked by probability? Include the file and line number where I should add a guard clause.

The model usually returns three or four hypotheses. I check the top two in my codebase. This resolves roughly 70% of my runtime errors in under five minutes. The remaining 30% require me to reproduce the issue locally, which the AI cannot do for me.

## 3. Writing Tests After the Feature Works

I write the feature first, then use AI to generate the test suite. I paste the implementation into the chat and ask for:

- Happy path tests
- Missing required fields
- Invalid types
- Boundary values (zero, negative numbers, empty strings)

I copy the generated tests into my test runner (Jest or pytest), run them, and fix the failures. On one service, this pushed my test coverage from 38% to 61% in a single afternoon. The AI does not write perfect tests—it misses business-logic edge cases I know about—but it catches the boring gaps I would otherwise skip.

## 4. Explaining Legacy Code

When I inherit a module with no documentation, I ask the AI to explain it function by function. I paste one file at a time and request:

- What this function does in plain language
- What assumptions it makes about input data
- Where it might fail

I keep the explanations in a markdown file inside the repository so the next developer does not have to repeat the process. This step does not replace reading the code, but it cuts my initial reading time in half.

## The Honest Limitation

AI is excellent at producing code that looks correct and subtle bugs that compile. I have shipped logic errors because an AI suggestion handled the common case perfectly and failed silently on null inputs. I now treat every AI-generated block as untrusted until it passes my test suite and my own code review. The trade-off is speed versus vigilance: I move faster, but I cannot stop paying attention.

## My Rule

I use AI to write drafts, not to make decisions. Architecture, security boundaries, and data modeling still require my full
