# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing My Edge

I've been writing production code for twelve years. The last eighteen months have changed my workflow more than the previous decade combined. But not in the way most people think.

## The Setup That Actually Works

I don't use AI to write entire features. I use it to eliminate the friction between "I know what to build" and "the code compiles."

**My daily stack:**
- **Cursor** as my primary editor (the Cmd+K inline edit is the killer feature)
- **GitHub Copilot** for boilerplate and test scaffolding
- **Claude 3.5 Sonnet** via API for architecture decisions and debugging complex logic
- **Local LLMs (Ollama + CodeLlama)** for sensitive code that can't leave my machine

The key: I treat each tool as a specialist, not a generalist.

## Where AI Saves Me Hours

### 1. Test Generation That Doesn't Suck

I used to spend 40% of feature time writing tests. Now I write the happy path and one edge case, then prompt:

```
Generate comprehensive unit tests for this function. Cover: null inputs, empty arrays, boundary values, and the error cases I've documented in comments. Use Vitest. Match the existing test style in this file.
```

Cursor produces 80-90% of what I need. I review, fix the 10-20% that's wrong (usually mocking strategy or async handling), and move on. **Net savings: ~3 hours per feature.**

### 2. Refactoring Without Fear

Last month I needed to extract a 400-line God class into three focused services. Old way: two days of careful surgery. New way:

1. Paste the class into Claude with: "Identify the distinct responsibilities here. Propose a clean separation with interfaces."
2. Review the proposal. Adjust boundaries.
3. Ask: "Generate the three service classes and the factory. Keep all public methods intact."
4. Run tests. Fix the 3-4 compilation errors. Done in 90 minutes.

### 3. Debugging Obscure Errors

When TypeScript gives me a 47-line error message involving conditional types and infer, I paste it to Claude with the relevant files. It explains the root cause in plain English and suggests the fix. **Success rate: ~85%.** The other 15% are genuinely novel type system edge cases where the AI hallucinates.

### 4. Documentation That Exists

I hate writing docs. But I hate outdated docs more. Now I add a comment block before complex functions:

```typescript
// PURPOSE: Calculates shipping cost based on zone, weight, and service level
// INPUTS: zone (1-9), weight in grams, serviceLevel ('ground' | 'air' | 'express')
// RETURNS: cost in cents, or throws ValidationError
// EDGE CASES: zone 9 adds $15 surcharge; express caps at 20kg
```

Then: "Generate JSDoc from this comment block and add usage examples." Done.

## Where I Still Do It Myself

**Architecture decisions.** AI optimizes for local coherence, not system-level tradeoffs. It won't tell you that extracting this service creates a distributed transaction problem, or that the abstraction you're building matches a pattern that failed in your codebase three years ago.

**Code review.** I read every line AI generates. I've caught:
- SQL injection vulnerabilities in generated query builders
- N+1 query patterns in ORM usage
- Race conditions in async initialization
- Hardcoded secrets in config examples

**The "why" comments.** AI writes "what" comments perfectly. It cannot write "we chose this approach because the legacy payment gateway requires ISO-8859-1 encoding and we lost two days debugging that last year."

## The Honest Trade-off

**I'm losing fluency in the standard library.**

Six months ago I could write a complex `reduce` with `Map` manipulation from memory. Now I tab-complete through Copilot's suggestion. When I'm on a plane without internet, I'm slower. I've started keeping a "no-AI Friday" practice—one day a week writing pure code—to maintain the muscle memory.

Whether that trade-off is worth it depends on your career stage. For me, shipping 3x features with 80% of the mental load is the right call. Your threshold may differ.

## My Rules of Engagement

1. **Never paste production secrets or PII** — use local models for that code
2. **Always run the test suite** after AI-generated changes, even "trivial" ones
3. **Commit AI-generated code separately** with a prefix like `ai:` so git blame tells the truth
4. **Delete the prompt comment** after verifying the output — future you doesn't need to know you asked an LLM to write a regex
5. **If I can't explain the generated code, I don't commit it** — this rule has saved me at least six production incidents

## The Bottom Line

AI hasn't made me a better engineer. It's made me a faster engineer *at the things that don't require engineering judgment*. The judgment part—architecture, tradeoffs, "why not this way"—that's still entirely mine.

The developers who get replaced aren't the ones using AI. They're the ones pretending AI replaces judgment.

---

*What's your AI workflow? I'm always stealing good patterns. Drop a comment or find me on GitHub.*
