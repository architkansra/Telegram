# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and TypeScript types. Last month I did the same task in 45 minutes. The difference wasn't skill—it was changing *where* I apply AI in my workflow.

Here's the system that actually works for me, with the specific tools, prompts, and the one place I still don't trust it.

## The Workflow That Changed Everything

### 1. Spec First, Code Second

I stopped asking AI to "build me a feature." Instead, I write a detailed spec in a markdown file, then feed it to the model.

**My spec template:**
```markdown
## Feature: User Export API
### Input
- userId: string (UUID)
- format: 'csv' | 'json' | 'xlsx'
- dateRange?: { start: Date, end: Date }
- fields?: string[] // optional field selection

### Output
- Streamed response (not buffered)
- Filename: `export-{userId}-{timestamp}.{ext}`
- Headers: Content-Disposition, Content-Type

### Error Cases
- 404: user not found
- 403: requesting user != target user (unless admin)
- 400: invalid format, dateRange.start > dateRange.end
- 500: database timeout > 30s

### Constraints
- Must not load entire dataset into memory
- Use existing Prisma client from context
- Follow existing error handling pattern in /src/errors
```

I save this as `specs/user-export.md`, then prompt:

> "Implement this spec exactly. Use the existing patterns in `/src/routes` and `/src/services`. Return only the new files and the minimal diffs to existing files."

This alone eliminated 80% of the back-and-forth where AI hallucinates APIs that don't exist in my codebase.

### 2. Context Window Management

I learned the hard way that dumping my entire codebase into the prompt produces worse results than surgical context.

**What I include:**
- The spec file
- 3-5 most relevant existing files (route handler, service, types, error classes)
- The `package.json` dependencies section

**What I exclude:**
- Test files (unless I'm asking for tests)
- Config files (unless changing them)
- Anything in `node_modules`

I use a simple bash function to assemble context:

```bash
# In my .zshrc
ai-context() {
  local spec="$1"
  shift
  cat "$spec"
  echo -e "\n\n--- RELEVANT FILES ---\n"
  for file in "$@"; do
    echo -e "\n### $file\n\`\`\`typescript\n$(cat "$file")\n\`\`\`"
  done
}

# Usage: ai-context specs/user-export.md src/routes/users.ts src/services/export.ts src/types/api.ts > context.txt
```

Then I paste `context.txt` into the chat. Takes 15 seconds. Saves hours of "no, that's not how we do auth here" corrections.

### 3. Incremental Implementation with Verification Gates

I never ask for the whole feature at once. I break it into steps with verification between each:

| Step | Prompt | Verification |
|------|--------|--------------|
| 1 | "Create the TypeScript types and Zod schemas for the input/output" | `npm run typecheck` passes |
| 2 | "Write the service function with streaming, no route handler yet" | Unit test with mocked Prisma passes |
| 3 | "Add the route handler with auth middleware integration" | `curl` against local dev server returns 200 |
| 4 | "Add integration test hitting real database" | Test passes in CI pipeline |

If any verification fails, I paste the error and the relevant file back to the model. Usually fixes in one round.

### 4. The "Explain Your Reasoning" Trick

When AI suggests something that feels off, I add: "Explain your reasoning for this approach, including trade-offs vs alternatives."

This caught a memory leak once. The model wanted to buffer the entire CSV in memory before streaming. Its explanation revealed it didn't realize our export datasets routinely hit 500k rows. I corrected: "Use a transform stream, process in batches of 1000." Fixed.

## Concrete Time Savings

Tracking my last 20 features (mix of backend, frontend, infra):

| Task Type | Before AI | With This Workflow | Time Saved |
|-----------|-----------|-------------------|------------|
| CRUD API endpoint | 90 min | 25 min | 72% |
| React form with validation | 120 min | 40 min | 67% |
| Database migration + types | 45 min | 12 min | 73% |
| Integration test suite | 60 min | 20 min | 67% |
| Dockerfile + CI config | 40 min | 10 min | 75% |
| **Weighted average** | **~75 min** | **~24 min** | **~68%** |

The 68% figure holds across complexity levels. Simple stuff goes faster proportionally; complex stuff still saves time but the absolute hours reclaimed are higher.

## Tools I Actually Use Daily

- **Claude 3.5 Sonnet** (via API) for implementation — best at following specs and existing patterns
- **GPT-4o** for architecture discussions — better at "should I use X or Y" reasoning
- **Cursor** (IDE) for inline edits and tab completion — ~30% of my AI interactions
- **GitHub Copilot Chat** for quick "how do I..." questions without leaving the editor

I pay for all three. The $60/month total pays for itself in the first feature.

## The Honest Limitation: Refactoring Legacy Code

Here's where this breaks down.

I tried using this workflow on a 2,000-line Express route handler that had grown organically over three years. No tests. Inconsistent patterns. Implicit dependencies on global state.

The AI produced code that *looked* correct but introduced three subtle bugs:
1. Assumed `req.user` exists (sometimes it's `req.auth`)
2. Used `async/await` in a middleware that expected callbacks
3. Missed a side-effect in a nested callback that updated a cache

The spec was clear. The context included the file. But the model couldn't infer the *unwritten rules* of a messy codebase.

**My rule now:** AI writes new code in clean areas. I refactor legacy code manually, then add tests, *then* AI can extend it.

This limitation isn't going away soon. Models don't have the institutional knowledge that lives in a team's collective head. They only see what's in the files.

## What I'd Tell My Past Self

1.
