# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and TypeScript types. Last week I did it in 45 minutes. The difference wasn't skill—it was changing *where* I apply AI in my workflow.

Most developers I talk to either reject AI entirely or expect it to write entire features from a prompt. Both approaches miss the sweet spot. Here's what actually works for me after six months of daily use.

## The Workflow That Changed Everything

### 1. Spec First, Code Second

I stopped asking "write me a user authentication service." Instead, I write a detailed spec in a markdown file:

```markdown
## Auth Service Requirements
- JWT access tokens (15min expiry) + refresh tokens (7 days)
- bcrypt with cost factor 12
- Rate limiting: 5 attempts per IP per minute
- Return 401 with specific error codes: TOKEN_EXPIRED, INVALID_CREDENTIALS, RATE_LIMITED
- TypeScript strict mode, no `any`
- Unit tests for happy path + 3 error cases
```

Then I feed this to the AI with: "Implement this exact spec. Here's my existing project structure: [paste tree output]."

The key difference: I'm the architect, AI is the builder. I catch design flaws in the spec (which takes 10 minutes) rather than in the code review (which takes an hour).

### 2. Context Window Management

I learned the hard way that dumping my entire codebase into the prompt produces hallucinated imports and phantom functions. Now I use a three-file rule:

- **File 1**: The spec (above)
- **File 2**: The exact file I'm modifying or the interface I'm implementing
- **File 3**: One related file for pattern consistency (e.g., how we handle errors elsewhere)

This keeps the AI grounded. When I need broader context, I use Cursor's `@codebase` or continue's `@workspace` sparingly—usually just to find "where do we define our Prisma models?"

### 3. Test-Driven AI Development

I write the test file first, then ask AI to make it pass. Example:

```typescript
// auth.service.test.ts - I write this
describe('AuthService.login', () => {
  it('returns access + refresh tokens on valid credentials', async () => {
    const result = await service.login('user@example.com', 'correctPassword');
    expect(result.accessToken).toBeDefined();
    expect(result.refreshToken).toBeDefined();
    expect(jwt.verify(result.accessToken)).toMatchObject({ sub: 'user-id' });
  });

  it('throws RATE_LIMITED after 5 failed attempts', async () => {
    for (let i = 0; i < 5; i++) {
      await expect(service.login('user@example.com', 'wrong')).rejects.toThrow('RATE_LIMITED');
    }
  });
});
```

Then: "Make these tests pass. Use the existing UserRepository and JwtService from @user.repository.ts and @jwt.service.ts."

This forces me to define the API contract upfront. The AI can't "creatively" change the return shape because the tests pin it down.

## Specific Tools That Earn Their Keep

| Tool | What I Use It For | Monthly Cost |
|------|-------------------|--------------|
| **Cursor** | Primary IDE, inline edits, `@codebase` queries | $20 |
| **GitHub Copilot** | Boilerplate in VS Code when I'm not in Cursor | $10 |
| **Claude 3.5 Sonnet** | Complex refactors, architecture decisions via API | ~$15 API credits |
| **Continue.dev** | Local model (Codestral) for sensitive code | Free (self-hosted) |

I keep Copilot only because its tab completion is faster for simple loops and mappings. Everything substantive goes through Cursor or Claude.

## Concrete Time Savings (My Actual Numbers)

Tracking my own PRs over 8 weeks:

| Task Type | Before AI | After AI | Time Saved |
|-----------|-----------|----------|------------|
| CRUD endpoint with validation | 45 min | 12 min | 73% |
| Database migration + types | 30 min | 8 min | 73% |
| Unit test suite (15 tests) | 60 min | 22 min | 63% |
| Refactor callback hell → async/await | 90 min | 35 min | 61% |
| **Average across all tasks** | — | — | **~65%** |

The 65% figure holds because AI handles the *mechanical* parts: typing imports, writing repetitive test cases, generating Zod schemas from TypeScript interfaces. I still spend the same time on architecture decisions and debugging subtle bugs.

## The Honest Limitation: AI Cannot Debug Your Business Logic

Here's where I lose time trusting AI: **logic bugs that pass tests but violate requirements.**

Last month I asked AI to implement a "transfer funds between accounts" function. It wrote beautiful code with proper locking, idempotency keys, and audit logging. Tests passed. But it missed a critical rule: *transfers between accounts owned by the same user should be instant, while cross-user transfers require 24-hour review.*

The spec didn't mention this because I forgot it. The AI couldn't know it. The bug reached staging before QA caught it.

**Trade-off**: AI amplifies your specification quality. If your spec has holes, AI produces confident, well-tested code that does the wrong thing. I now spend *more* time writing specs than I used to spend writing code—and that's the right inversion.

## My Current Prompt Template

I keep this in a snippet for every new task:

```
## Task
[One sentence: what am I building?]

## Spec
[Detailed requirements, error cases, edge cases, types]

## Context Files
@file1.ts @file2.ts

## Constraints
- Follow existing patterns in @file1.ts
- No new dependencies without approval
- All async functions must handle AbortSignal
- Return Result<T, E> type, never throw

## Output
- Implementation file only
- No explanations unless I ask
```

The "no explanations" constraint saves me from reading three paragraphs of "Here's the implementation..." before seeing code.

## What I Won't Use AI For (Yet)

- **Database schema design** — normalization decisions have too many downstream consequences
- **Security-sensitive code** — auth, encryption, payment flows get human review first
- **Performance-critical paths** — AI doesn't know my specific load patterns
- **Code reviews** — I tried. It misses architectural inconsistency across PRs

---

The productivity gain isn't magic. It's
