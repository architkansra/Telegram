# Developer productivity with AI

# How I Use AI to Save 10 Hours of Engineering Time Every Week

When developers talk about AI productivity, the conversation usually focuses on code autocomplete. Having an editor guess the next five tokens of a function is convenient, but shaving three seconds off writing a `for` loop does not move the needle on real project velocity.

Real leverage comes from delegating the cognitive grunt work: generating boilerplate, reverse-engineering unfamiliar codebases, building comprehensive test suites, and translating data structures.

Over the past few years of integrating language models into my local development setup, I have tracked my output and refined my workflows. By shifting low-context, high-friction tasks to local and cloud-based models, I consistently save between 8 and 12 hours of engineering time each week. 

Here is the exact framework, tooling setup, and operational trade-offs I rely on.

---

## 1. Test Scaffolding for Legacy and Edge Cases

Writing tests is essential, but manually typing out mock objects, assertions, and boundary-value tests for edge cases is time-consuming. This is where models deliver the highest return on investment.

Instead of writing tests from scratch, I feed the model my source function alongside the existing testing conventions of the project, then ask it to target edge cases specifically.

### The Workflow

Take this simple rate-limiter utility written in TypeScript:

```typescript
export interface TokenBucketOptions {
  capacity: number;
  refillRatePerSecond: number;
}

export class TokenBucket {
  private tokens: number;
  private lastRefill: number;

  constructor(private options: TokenBucketOptions) {
    this.tokens = options.capacity;
    this.lastRefill = Date.now();
  }

  public allowRequest(tokensRequested: number = 1): boolean {
    this.refill();
    if (this.tokens >= tokensRequested) {
      this.tokens -= tokensRequested;
      return true;
    }
    return false;
  }

  private refill(): void {
    const now = Date.now();
    const elapsedSeconds = (now - this.lastRefill) / 1000;
    const tokensToAdd = elapsedSeconds * this.options.refillRatePerSecond;

    this.tokens = Math.min(this.options.capacity, this.tokens + tokensToAdd);
    this.lastRefill = now;
  }
}
```

Instead of asking a generic "write tests for this," I use a structured prompt:

```text
Act as a senior QA engineer using Vitest.
Analyze the provided TokenBucket class.
Write a suite of unit tests covering:
1. Normal token consumption.
2. Exhaustion when requests exceed capacity.
3. Fractional refill rates over mocked time intervals.
4. Edge cases: requests for 0 tokens, requests for negative tokens, and sudden large bursts.
Do not explain the code. Output only runnable TypeScript.
```

The model spits out 80 lines of runnable tests using `@sinonjs/fake-timers` or Vitest’s built-in timers. I spend two minutes verifying the assertions rather than twenty minutes writing boilerplate setup code.

---

## 2. Deterministic Schema and Contract Translation

Converting data contracts across boundaries—like transforming a PostgreSQL schema into TypeScript interfaces, Zod validation schemas, or Go structs—is tedious and prone to typos.

Instead of hunting for an obscure CLI tool or writing manual mappings, I pass the raw schema directly to a model inside my terminal.

### Example Transformation

**Input (SQL):**
