# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Still Falls Short)

I've been writing production code for twelve years. The last two have looked different—not because AI writes my code for me, but because it changed which parts of the job consume my mental energy.

Here's the honest breakdown of what works, what doesn't, and the specific workflows I've settled into.

## The Mental Model Shift

Stop thinking of AI as a junior developer you're mentoring. Think of it as a **steroid-enhanced autocomplete with context awareness**.

The developers I see struggling are the ones treating ChatGPT like Stack Overflow with better formatting. They paste error messages and hope for fixes. That works for syntax errors. It fails spectacularly for architecture decisions, race conditions, and "why is this slow in production but fast locally?"

My rule: **AI handles the mechanics. I handle the intent.**

## My Daily Workflow (Concrete Tools, Real Numbers)

### 1. Boilerplate Generation: 80% Time Savings

**Tool:** GitHub Copilot in VS Code (not the chat panel—the inline suggestions)

**What I delegate:**
- Test file scaffolding with realistic mock data
- API route handlers with proper error wrapping
- Database migration files with indexes and constraints
- TypeScript interfaces from JSON schemas
- Dockerfiles and docker-compose configs for new services

**Example:** Last week I needed a new microservice with PostgreSQL, Redis caching, and structured logging. Copilot generated the project structure, `docker-compose.yml`, `Dockerfile`, Prisma schema with proper relations, and a health-check endpoint in about 4 minutes. Writing that manually: 35-45 minutes.

**The catch:** I still review every generated file. Copilot hallucinates imports, uses deprecated APIs, and occasionally invents config options that don't exist. But reading is faster than writing.

### 2. Refactoring Large Files: 60% Time Savings

**Tool:** Cursor (Cmd+K inline editing) or Copilot Chat with "Edit" mode

**Workflow:**
1. Highlight a 300-line function
2. Prompt: "Extract the validation logic into a separate class. Keep the same public interface. Add JSDoc comments."
3. Review the diff line by line
4. Run tests
5. Commit

**Real example:** A legacy Express route handler doing auth, validation, business logic, and response formatting. Split into four files in 12 minutes. Manual extraction would've taken 45+ with the inevitable "oops I forgot to pass the request context" bugs.

**Limitation:** AI struggles when refactoring touches **cross-file dependencies**. It'll update the function signature but miss the three call sites in other modules. I run `grep -r "functionName" --include="*.ts"` after every refactor.

### 3. Exploring Unfamiliar Codebases: 70% Faster Onboarding

**Tool:** Sourcegraph Cody or Cursor's `@codebase` context

**Scenario:** Debugging a payment integration in a 200k-line monorepo I've never touched.

**Old way:** `grep` for keywords, trace call chains manually, read 15 files to understand the flow.

**New way:** Ask "Trace the execution path from `POST /api/charges` to the Stripe SDK call. Show me every middleware and service involved."

Cody returns a call graph with file paths and line numbers. I still read the critical files, but I skip the archaeological dig.

**Trade-off:** The AI occasionally misses dynamic imports or plugin-based architectures. I verify by searching for `require(` or `import(` patterns in the returned paths.

### 4. Writing Tests: The 50/50 Split

**Tool:** Copilot Chat with `@workspace` context

**What works well:**
- Happy-path unit tests for pure functions
- Integration test scaffolding (test DB setup, cleanup helpers)
- Property-based test generators for complex input validation

**What I still write myself:**
- Edge cases requiring domain knowledge ("what happens when the idempotency key collides with a retry?")
- Contract tests between services
- Load test scenarios

**My rule:** AI writes the test *structure*. I write the *assertions that matter*.

### 5. Documentation That Actually Gets Maintained

**Tool:** Custom script + GPT-4o API (not chat interface)

I built a tiny CLI that:
1. Finds all exported functions/classes in `src/`
2. Checks for existing JSDoc
3. Sends missing ones to GPT-4o with the full file context
4. Outputs a reviewable diff

```bash
npm run docs:generate -- --dry-run  # shows diff
npm run docs:generate -- --apply    # writes files
```

**Result:** 90% coverage on public APIs in two hours. The generated docs are... fine. Not inspiring. But they're accurate, consistent, and—crucially—**updateable**. When I change a function signature, I re-run the script. The docs don't rot.

## The Honest Limitation: AI Cannot Hold Architectural Context

Here's the one trade-off no vendor admits: **AI has no persistent mental model of your system.**

It sees the 10-20 files you feed it in a session. It doesn't know:
- The technical debt decision from six months ago that shaped the current module boundaries
- Why the team chose eventual consistency over distributed transactions for the ordering pipeline
- That `UserService` is slated for extraction next quarter so new coupling there is technical debt

I've watched senior developers accept AI suggestions that **locally optimize but globally degrade**—adding a parameter to avoid a refactor, introducing a circular dependency because "it works," duplicating logic instead of extracting a shared utility because the AI didn't see the existing one three directories up.

**My guardrail:** Every AI-generated change that touches module boundaries, data flow, or public interfaces gets a human architecture review. No exceptions.

## Tools I Pay For (And Why)

| Tool | Monthly Cost | Primary Use Case |
|------|-------------|------------------|
| GitHub Copilot | $10 | Inline completion, boilerplate |
| Cursor Pro | $20 | Multi-file refactoring, codebase chat |
| Sourcegraph Cody | Free (team) | Cross-repo navigation, legacy spelunking |
| GPT-4o API | ~$15 | Documentation generation, commit message drafting |

Total: ~$45/month. My employer covers it. Would I pay personally? Yes—Cursor alone saves me 5-8 hours weekly.

## Tools I Tried and Dropped

- **Codeium:** Free but slower suggestions, worse context handling
- **Tabnine:** Privacy-focused but suggestion quality lagged 6+ months behind
- **Amazon CodeWhisperer:** Great for AWS SDK
