# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Fails Me)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and TypeScript types. Last week I did it in 45 minutes. The difference wasn't skill—it was changing how I prompt.

Here's the system that actually works for me, with the specific prompts, tools, and the one area where AI still costs me more time than it saves.

## My Daily Stack

**Primary:** Cursor (VS Code fork) with Claude 3.5 Sonnet  
**Secondary:** GitHub Copilot Chat for quick inline edits  
**Occasional:** ChatGPT Plus for architecture discussions when I'm away from my IDE

I pay for all three. The $50/month total pays for itself in a single afternoon.

## The Prompt Pattern That Changed Everything

Bad prompt: "Write a GraphQL resolver for users."

Good prompt (what I actually use):

```
Create a GraphQL resolver for fetching users with:
- Pagination (first/after cursor-based)
- Filtering by role, status, createdAt range
- Sorting by name, email, createdAt
- Proper error handling with custom error codes
- TypeScript types matching our existing schema in src/types/user.ts
- Follow the pattern in src/resolvers/postResolver.ts
- Include JSDoc comments for public methods
```

The key differences: **context files**, **explicit patterns to follow**, **specific requirements upfront**. I paste 2-3 relevant files into the chat before asking. Cursor makes this trivial with `@file` references.

## My Actual Workflow

### 1. Scaffold First, Refine Second

I never ask for production code in one shot. I ask for a scaffold:

```
Generate the file structure and TypeScript interfaces for a user service with:
- UserRepository interface
- UserService class with DI
- Unit test file structure using Vitest
- No implementation yet, just signatures and types
```

Then I implement the tricky parts myself, use AI for the boilerplate.

### 2. Test-Driven AI Development

This is counterintuitive but works: **write the test first, then ask AI to make it pass.**

```typescript
// I write this
describe('UserService.getUsers', () => {
  it('returns paginated results with cursor', async () => {
    const result = await service.getUsers({ first: 10, after: 'cursor123' })
    expect(result.edges).toHaveLength(10)
    expect(result.pageInfo.hasNextPage).toBe(true)
  })
})
```

Then: "Make this test pass. Follow the repository pattern in @src/repositories/baseRepository.ts"

AI writes implementation. I verify. If tests pass, I move on. If not, I debug—usually a type mismatch or edge case the AI missed.

### 3. Refactoring with "Explain First"

Before touching legacy code, I ask:

```
Explain what this function does, its side effects, and what could break if I change the return type from User[] to PaginatedResponse<User>
```

Then I decide. The explanation is often more valuable than the code.

## Concrete Time Savings

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| GraphQL resolver + types + tests | 3 hrs | 45 min | 80% time saved |
| REST endpoint with validation | 45 min | 12 min | Zod schemas generated instantly |
| Database migration + rollback | 30 min | 8 min | Still review every line |
| Unit test suite (20 cases) | 2 hrs | 35 min | I write 3-4 key tests, AI generates rest |
| Code review prep (self-review) | 20 min | 5 min | "Summarize changes and risks for PR description" |

**Total weekly savings: ~12 hours.** I reinvest that in architecture, mentoring, and the work AI can't do.

## Where AI Still Fails Me (The Honest Trade-off)

**Complex business logic with implicit domain knowledge.**

Example: Our pricing engine has rules like "enterprise customers get volume discount only if they've been active >90 days AND their last invoice was paid on time AND they're not in a trial period." These rules live in Jira tickets, Slack threads, and tribal knowledge—not code.

When I ask AI to implement this, it:
- Misses the "last invoice paid on time" condition
- Invents a `trialEndDate` field that doesn't exist
- Assumes a `CustomerStatus` enum that's actually a string union

I spend 40 minutes fixing the generated code vs. 25 minutes writing it myself from scratch.

**Rule I follow now:** If the logic requires context not in the codebase, I write it. If it's pure transformation/validation/boilerplate, AI does it.

## Prompts I Keep in My Snippets

Save these. Use them daily.

**For PR descriptions:**
```
Summarize this diff for a PR description. Include: what changed, why, testing done, risks, and any follow-up needed. Keep it under 200 words.
```

**For debugging:**
```
This test fails: [paste error]. The relevant files are @src/services/x.ts @src/repositories/y.ts. Explain the bug and fix it.
```

**For learning unfamiliar code:**
```
Walk me through this authentication flow. What are the entry points, where are tokens validated, and what happens on expiry? Point me to specific files.
```

**For refactoring safety:**
```
What calls this function? Show me all call sites in the codebase and what they expect as return values.
```

## The Meta-Skill: Prompting as Programming

Treating prompts like code—version controlled, reviewed, refined—changed everything. I have a `prompts/` folder in my dotfiles repo:

```
prompts/
├── graphql-resolver.md
├── rest-endpoint.md
├── vitest-suite.md
├── pr-description.md
└── code-explanation.md
```

Each is a tested, refined prompt template. When a prompt works well, I save it. When it fails, I update it. This compounds.

## One Thing I Won't Automate

**Architectural decisions.** AI suggests patterns. I choose them.

Last month AI recommended a mediator pattern for our event system. Looked clean. Would have added 3 abstraction layers for 5 event types. I said no, used a simple event emitter instead. Saved weeks of future maintenance.

AI optimizes for *code that works*. I optimize for *code my team can delete in two years*. Those goals diverge more than people admit.

---

**Bottom line:** AI is a power tool, not a replacement. It handles the 70% of coding that's mechanical. The 30% that requires judgment, context, and taste—that's still mine. And honestly, that's the part I enjoy anyway.
