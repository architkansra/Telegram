# Developer productivity with AI

# Developer Productivity with AI: A Practical Playbook for Shipping Better Code Without Outsourcing Judgment

I use AI in my development workflow the same way I use a strong junior teammate: fast at drafting, useful at exploring alternatives, and absolutely not a substitute for review. The gains are real, but they are not evenly distributed. AI makes boilerplate, tests, migrations, and unfamiliar APIs cheaper. It does not make architecture, ownership, or debugging instincts optional.

The useful question is not “Can AI write code?” It can. The useful question is: where does AI remove friction from your week without moving risk into production?

This is the workflow I recommend, the failure modes I watch for, and the metrics I use to tell whether the tooling is actually helping.

## The short version

AI improves developer productivity when it is attached to a tight loop:

1. Define a narrow task.
2. Provide context: file tree, constraints, examples, acceptance criteria.
3. Generate a draft.
4. Review the diff line by line.
5. Run tests, linters, and type checks.
6. Measure cycle time, defect rate, and rework.

If any part of that loop is missing, the speed you gain up front often comes back as review churn, subtle bugs, or code nobody fully understands.

## Where AI genuinely helps

### 1. Boilerplate and mechanical edits

The highest-confidence wins are repetitive changes:

- Renaming a field across a codebase
- Adding validation to several endpoints
- Converting one interface shape to another
- Generating CRUD scaffolding
- Writing migration skeletons
- Creating test fixtures

For example, if I need to add pagination to twelve list endpoints, I do not ask the model to “redesign the API.” I ask it to apply one consistent pattern across files I point it to, then I inspect the diff. A task like that can drop from hours of tedious editing to a focused review session.

A good prompt looks like this:

> In this repo, list endpoints under `src/routes/` follow the pattern in `users.ts`. Add `limit` and `cursor` query params to the remaining list endpoints. Keep response shape unchanged except adding `nextCursor`. Do not change auth middleware. Show me the diff before applying changes.

That prompt works because it defines scope, examples, invariants, and review expectations.

### 2. Test generation

AI is excellent at producing a first pass at tests, especially around pure functions, validation logic, and regression cases. I often ask for:

- Happy path
- Boundary values
- Invalid input
- Permission denied
- Idempotency
- Regression test for a bug I just fixed

The key is to verify that the tests fail for the right reason. A test that passes immediately proves very little. I want to see it fail against the broken behavior, then pass after the fix.

### 3. Exploring unfamiliar territory

When I touch a library I do not use often, AI can compress the orientation phase. I ask it to explain the mental model, list common pitfalls, and sketch a minimal working example. Then I read official docs before trusting details.

Used this way, AI is a map, not a tour guide I follow blindly.

### 4. Rubber-duck debugging

Sometimes the fastest debugging move is explaining the problem out loud. A model can reflect the explanation back and surface the assumption I glossed over. The best prompts include the exact error, the relevant code, what I expected, what happened, and what I already ruled out.

Weak prompt:

> Why is this broken?

Strong prompt:

> TypeScript build fails with `Property 'tenantId' does not exist on type 'SessionUser'` after changing auth middleware. `SessionUser` is defined in `src/auth/session.ts`. I expected middleware to attach `tenantId` before route handlers run. I already checked that the session lookup returns `tenant_id` from the database. List the three most likely causes and the smallest check for each.

That usually gets me to the real issue faster than staring at the screen.

## Where AI hurts productivity

The biggest productivity loss is not bad code. It is plausible code.

AI tends to produce output that looks coherent before it is correct. That creates three traps.

### Trap 1: Accepting large diffs

If the diff is bigger than you can review carefully, you are not saving time. You are deferring risk. My rule: keep AI-assisted changes small enough to understand in one sitting. If a task grows beyond roughly a few hundred lines, split it.

### Trap 2: Hidden design drift

A model may solve the local problem while violating a system-wide convention: error handling, logging, authorization boundaries, transaction scope, retry policy, or observability. Those mistakes are expensive because they compile.

I counter this by giving the model explicit constraints:

- Follow existing error wrapper in `src/lib/errors.ts`
- Do not bypass `requireTenant()`
- Keep database writes inside one transaction
- No new dependencies without asking
- Preserve public API response shape

### Trap 3: Owning code you do not understand

If you
