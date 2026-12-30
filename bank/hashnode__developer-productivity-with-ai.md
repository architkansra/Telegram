# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates more work than it solves.

## The Setup That Actually Works

I run Cursor as my daily driver with Claude 3.5 Sonnet as the primary model. For context-heavy refactoring, I switch to GPT-4o. I keep a local Ollama instance running CodeLlama-34B for offline work and sensitive codebases.

My `.cursorrules` file is 200 lines. It encodes our team conventions: TypeScript strict mode, Zod for validation, React Query for server state, testing with Vitest and React Testing Library. Every AI suggestion passes through this filter.

## Where the Time Goes

**Boilerplate elimination: 40% time savings**

Creating a new API endpoint used to take 45 minutes: route definition, Zod schema, service layer, repository pattern, error handling, tests, OpenAPI docs. Now I write a three-line comment describing the endpoint and hit Tab. The first pass is 80% complete. I spend 8 minutes reviewing and fixing the inevitable off-by-one errors in the validation logic.

**Test generation: 60% time savings**

I feed the AI a component and ask for "happy path, edge cases, and error boundary tests." It produces 150 lines of Vitest code in 30 seconds. I delete the 30% that tests implementation details instead of behavior, add two missing error scenarios the AI missed, and commit. What took two hours now takes 45 minutes.

**Refactoring large files: 50% time savings**

A 2,000-line legacy service class needed splitting into domain services. I pasted the file, described the target architecture, and got a reasonable first cut. The AI created circular dependencies in three places and missed a transaction boundary. Fixing those took longer than writing from scratch would have for a junior dev, but for me it was a 3-hour job instead of 6.

## The Workflow That Sticks

**Morning: Context loading (15 minutes)**

I open the PR I'm working on, paste the relevant files into a new Cursor chat, and write a one-paragraph spec. "Add pagination to the user search endpoint. Cursor-based, max 50 per page, sort by created_at desc. Return total count in header." This context stays active all day.

**Implementation loop (2-3 hours)**

I work in 25-minute blocks. Write spec → generate → review → test → commit. The review step is non-negotiable. I've caught SQL injection vulnerabilities, missing authorization checks, and N+1 queries that the AI introduced confidently.

**Afternoon: Integration and cleanup (1 hour)**

Run the full test suite. Fix the three integration failures caused by AI-generated mocks that don't match real database behavior. Update the OpenAPI spec if the AI drifted from the contract.

## The Honest Trade-off

**Debugging AI-generated code takes a different mental model.**

When I write code myself, I hold the execution path in my head. When AI writes it, I have to reconstruct the logic from the output. For familiar patterns—CRUD endpoints, form components, data fetching hooks—this is fast. For novel algorithms or complex state machines, I spend 2x longer understanding the AI's approach than I would writing my own.

I learned this the hard way on a WebSocket reconnection handler. The AI produced elegant-looking exponential backoff with jitter. It took me four hours to trace a race condition where rapid connect/disconnect cycles leaked event listeners. Writing it myself would have taken two hours with zero leaks.

**Rule of thumb:** If I can't explain the algorithm to a junior dev in two sentences, I write it myself.

## Tools I Actually Pay For

- **Cursor Pro** ($20/month) — the tab completion alone justifies this
- **GitHub Copilot** ($10/month) — better for inline suggestions in VS Code when I'm not in Cursor
- **Raycast AI** ($8/month) — quick questions without leaving the keyboard

Total: $38/month. My employer covers it. If they didn't, I'd keep Cursor and drop the other two.

## What I Stopped Doing

- Writing JSDoc comments (AI generates accurate ones from function signatures)
- Manually creating migration files (AI reads the schema diff and writes safe migrations)
- Hand-rolling API clients (Orval generates typed clients from OpenAPI specs)
- Formatting PR descriptions (AI summarizes commits into conventional changelog format)

## The Metric That Matters

My PR cycle time dropped from 3.2 days to 1.8 days. Code review feedback shifted from "missing error handling" and "add tests" to "consider extracting this logic" and "this variable name is unclear." The baseline quality floor rose. The ceiling—architectural decisions, domain modeling, performance optimization—still requires me.

AI didn't make me a better engineer. It removed the drudgery so I can focus on the parts that actually require engineering judgment.
