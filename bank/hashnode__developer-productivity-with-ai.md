# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 hours go to architecture decisions, code review, and fixing the subtle bugs AI introduces.

Here's the workflow that actually works for me.

## My Daily Stack

**Primary:** Cursor (VS Code fork) with Claude 3.5 Sonnet  
**Secondary:** GitHub Copilot for inline completions  
**Occasional:** ChatGPT Plus for architectural discussions  
**Local:** Ollama running CodeLlama 34B for offline work

I pay for all three subscriptions. The $60/month total pays for itself in a single afternoon.

## The Workflow That Stuck

### 1. Spec First, Code Second

I stopped asking AI to "build me a login system." Instead, I write a 50-100 line markdown spec:

```markdown
## Auth Module Spec
- JWT access tokens (15 min expiry), refresh tokens (7 days)
- Refresh token rotation with reuse detection
- bcrypt cost factor 12
- Rate limit: 5 attempts per IP per 15 minutes
- Redis-backed token blacklist for logout
```

Then I feed this to Cursor with: "Implement this spec in `/src/auth`. Use the existing Prisma schema. Follow the error handling pattern in `/src/utils/errors.ts`."

This produces working code 80% of the time. The other 20% needs me to fix import paths or adjust for my specific middleware setup.

### 2. Test-Driven AI Development

I write the test file first, then ask AI to make it pass.

```typescript
// auth.test.ts - I write this
describe('refresh token rotation', () => {
  it('rejects reused refresh tokens', async () => {
    const { accessToken, refreshToken } = await login(user);
    await refresh(refreshToken); // first use - works
    await expect(refresh(refreshToken)).rejects.toThrow('Token reused');
  });
});
```

Then: "Make this test pass. The refresh token logic lives in `src/auth/tokens.ts`."

This forces me to define the behavior upfront. AI is great at implementation, terrible at deciding what the behavior should be.

### 3. The "Explain This" Loop

When AI generates something I don't fully understand, I highlight it and ask: "Explain this like I'm a senior dev who's tired. What could go wrong in production?"

Last week it generated a Redis connection pool. The explanation revealed it wasn't handling connection failures gracefully. I caught a production incident before it happened.

## Concrete Time Savings

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| Boilerplate CRUD | 45 min | 8 min | Including tests |
| API endpoint + validation | 30 min | 6 min | Zod schemas from spec |
| Database migration | 20 min | 5 min | Prisma schema → migration |
| Bug reproduction script | 15 min | 3 min | Paste error, get script |
| Documentation | 60 min | 15 min | AI writes, I verify |

**Net result:** ~55% reduction in implementation time. The remaining time shifts to review and integration.

## Where AI Still Costs Me Time

**The honest trade-off:** AI generates code that *looks* correct but has subtle bugs I wouldn't write myself.

Three examples from the past month:

1. **Race condition in token refresh** — AI wrote a check-then-act pattern without a Lua script. Caught it in code review.
2. **Memory leak in WebSocket handler** — AI forgot to remove event listeners on disconnect. Found it during load testing.
3. **SQL injection via Prisma raw query** — AI used `$queryRawUnsafe` with string interpolation. My linter caught it, but only because I added a custom rule.

I now spend 30% more time in code review than before. But reviewing is faster than writing, so I still come out ahead.

## Rules I Enforce

1. **No AI-generated code merges without my eyes on every line**
2. **AI writes tests, I write the spec**
3. **No business logic in prompts — only implementation details**
4. **If I can't explain the AI's solution, I don't commit it**
5. **One AI tool per task — don't context-switch between Cursor, Copilot, and ChatGPT**

## The Meta Lesson

AI didn't make me a better programmer. It made me a better *editor*. The skill that matters now is spotting the 20% of generated code that's subtly wrong.

If you're senior, AI is a force multiplier. If you're junior, it's a trap — you won't know what's wrong until production teaches you.

---

**What's your experience?** I'm genuinely curious — what's the one AI workflow that stuck for you, and what's the worst bug it slipped past you?
