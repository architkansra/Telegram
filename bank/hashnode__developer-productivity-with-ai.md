# Developer productivity with AI

# How I Cut My Pull Request Cycle Time in Half Using AI Assistants

The most telling metric on my team's sprint board is not lines of code written; it is pull request cycle time. Writing code has rarely been the bottleneck in software engineering. The real friction lives in the connective tissue: translating an API specification into a schema, writing tedious unit test fixtures, debugging cryptic regular expressions, and parsing edge-case errors from logs.

When I integrated AI assistants directly into my IDE and command-line workflows, my goal was not to let a model write architecture on my behalf. My goal was to eliminate mechanical friction so I could spend my cognitive budget on systems design and data integrity.

Here is the exact framework, toolset, and prompt structure I use to accelerate delivery without sacrificing code quality.

---

## 1. Generating Deterministic Test Suites

Writing tests manually often leads to developer bias: we write tests that confirm our assumptions rather than tests that actively try to break our code. 

Instead of asking an AI to "write tests for this function," I feed it the interfaces and demand boundary testing.

### The Workflow

I isolate the function signature and the core type definitions. Then, I prompt the model with explicit boundary constraints:

```typescript
// input: user-tier-calculator.ts
export type UserMetrics = {
  accountAgeInDays: number;
  monthlySpendCents: number;
  disputeCount: number;
};

export type Tier = 'standard' | 'priority' | 'vip';

export function calculateUserTier(metrics: UserMetrics): Tier {
  // implementation logic
}
```

**The Prompt Pattern:**
> "Generate a Vitest suite for `calculateUserTier`. Do not test the happy path first. Write distinct test cases for:
> 1. Negative numbers and zero values.
> 2. Boundary thresholds (e.g., exactly at the spend limit for tier elevation).
> 3. Scenarios where `disputeCount` overrides high spend.
> Group tests logically using `describe` blocks. Use mock data factories rather than hardcoded inline objects."

This approach cuts my test-scaffolding time from 40 minutes to under 8 minutes. More importantly, it surfaces edge cases I would have skipped, such as handling floating-point inaccuracies or negative account ages.

---

## 2. Shell and Regex Translation

Complex Bash commands and regular expressions are notoriously difficult to write from memory and equally painful to read during reviews.

Before using AI for terminal tasks, creating a command to find and replace text across specific nested directories while ignoring `.git` and `dist` meant ten minutes of consulting man pages.

Now, I use CLI-integrated models (such as local models via Ollama or API-backed shell helpers) with a strict rule: **always explain the flags before execution.**

### Example Command Generation

**Prompt:**
> "Write a one-line POSIX-compliant shell command to find all `.log` files in `/var/log` modified more than 14 days ago, compress them into individual `.gz` archives, and print the total disk space recovered. Explain each flag."

The assistant returns the command along with a breakdown:
- `find /var/log -name "*.log" -mtime +14`
- `gzip`
- Size calculation logic using `awk`

I keep a lightweight terminal alias that feeds piped command output or compiler errors directly into a small, fast model to explain the stack trace. When an obscure C++ compilation error or a massive Webpack trace appears, passing the error through an AI utility highlights the missing header or mismatched dependency in seconds.

---

## 3. Boilerplate Interface and Schema Mapping

Mapping data across architectural boundaries—such as database rows to domain transfer objects (DTOs), or DTOs to API schemas—is necessary but tedious work.

When updating an internal service, I often need to convert a PostgreSQL schema into TypeScript interfaces and matching Zod validation schemas.

### Concrete Pattern:

```sql
CREATE TABLE operational_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_name VARCHAR(64) NOT NULL,
    payload JSONB NOT NULL,
