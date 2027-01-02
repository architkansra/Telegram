# Developer productivity with AI

# A Practical Workflow for AI-Assisted Software Engineering

Across two complex backend services and several internal tools, I tracked my pull request throughput and debugging hours to measure the actual impact of AI coding assistants. The raw output volume increased significantly, but raw lines of code are a vanity metric. What mattered was cycle time: taking a feature from an issue description to a deployed, tested branch.

Integrating large language models directly into the terminal and the editor reduced my average turnaround time on mid-sized features by roughly 40 percent. That speed came with caveats. When used carelessly, these models introduce subtle logic errors that consume twice as much time to debug as they took to generate.

Here is the structured workflow I rely on to maximize productivity while protecting code quality.

---

## 1. Context-Driven Scaffolding Over Open-Ended Prompts

Asking an assistant to "create an authentication service" results in generic, bloated code that rarely aligns with your architectural conventions. The model needs strict guardrails.

Instead of broad requests, I feed the model three specific pieces of context before asking for implementation:

1. **The target domain types or interfaces**
2. **The error handling convention**
3. **The external library versions already present in the project**

### Example Prompt Structure

```text
Context:
Here is our existing repository interface in Go:

type UserRepository interface {
    GetByID(ctx context.Context, id uuid.UUID) (*User, error)
    Save(ctx context.Context, user *User) error
}

Task:
Implement a UserService struct that handles user email verification. 

Constraints:
- Return sentinel errors defined in our domain package: ErrUserNotFound, ErrTokenExpired.
- Do not add external logging packages; use the standard library slog package passed via context.
- Wrap any database access errors with fmt.Errorf("user service: %w", err).
```

By providing the interface contracts upfront, the output integrates cleanly into the codebase without requiring a manual rewrite to match internal architectural patterns.

---

## 2. Inverse Test-Driven Development (TDD)

The most effective pattern I have found for code generation is what I call Inverse TDD:

1. I manually write the contract (interfaces, structs, and function signatures).
2. I manually write the core happy-path test and edge-case assertions using a testing framework like Jest, pytest, or Go's standard `testing` package.
3. I pass the interface and the failing test suite to the model and instruct it: *“Write the minimal implementation that makes these tests pass.”*

```typescript
// userValidator.test.ts
describe('validateUserPayload', () => {
  it('rejects usernames containing non-alphanumeric characters except underscores', () => {
    expect(validateUserPayload({ username: 'user@name' }).isValid).toBe(false);
    expect(validateUserPayload({ username: 'valid_user_1' }).isValid).toBe(true);
  });

  it('enforces a minimum length of 3 and maximum of 24 characters', () => {
    expect(validateUserPayload({ username: 'ab' }).isValid
