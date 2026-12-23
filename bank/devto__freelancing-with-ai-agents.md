# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,200 hours. Roughly 480 of those hours never touched my keyboard.

I'm not talking about Grammarly or Copilot autocomplete. I mean actual agents—autonomous loops that plan, execute, and iterate on deliverables while I sleep or work on higher-leverage tasks. The shift didn't happen overnight. It took six months of failed experiments, one furious client email, and a complete rewrite of how I scope projects.

Here's the system that actually works.

## The Agent Stack I Actually Use

**Primary: Claude Code (via API) + custom orchestration layer**
- Cost: ~$0.08 per 1K tokens, averaging $12-18 per project day
- Handles: scaffolding, test generation, refactoring, documentation, PR descriptions

**Secondary: GPT-4o for client-facing comms**
- Cost: ~$0.03 per 1K tokens
- Handles: status updates, scope clarification emails, meeting summaries

**Local: Ollama + Llama 3.1 70B for sensitive codebases**
- Cost: hardware only (I run on a Mac Studio M2 Ultra, 192GB RAM)
- Handles: anything under NDA or with proprietary logic

Total monthly agent spend: $180-320. My rate: $175/hr. The math works if agents save me just two hours a week.

## Where Agents Earn Their Keep

### 1. Scaffold-to-Spec (Saves ~6 hrs/project)

Client sends a Figma link and a Notion spec. I feed both to an agent with this prompt:

```
You are a senior React/TypeScript engineer. 
Read the Figma JSON (attached) and Notion spec (attached).
Generate:
1. File structure with component hierarchy
2. TypeScript interfaces matching the data models
3. React Query hooks for each API endpoint
4. Storybook stories for each component
5. Vitest unit tests with 80%+ coverage targets
6. A README with setup instructions

Output as a single diff-ready patch file.
```

The agent produces a 2,000-4,000 line patch in 3-4 minutes. I review, apply, fix the inevitable 15-20% hallucination rate (wrong prop names, missing imports, over-engineered abstractions), and commit. What used to take a full day now takes 90 minutes.

### 2. Test Generation for Legacy Codebases (Saves ~4 hrs/project)

Most freelance work is "add feature X to this 8-year-old Rails monolith." Writing tests for untested code is soul-crushing. My agent loop:

```
1. Clone repo locally
2. Run `bundle exec rspec --dry-run` to map existing test patterns
3. Identify untested models/controllers/services (simplecov --format json)
4. For each untested unit:
   - Read the source + 3 related files for context
   - Generate RSpec following project conventions
   - Run the single test; if it fails, iterate up to 3 times
5. Output summary: files tested, coverage delta, failures requiring human review
```

This runs overnight. I wake up to 200+ passing tests and a list of 12-15 files the agent couldn't crack (usually complex service objects with heavy external dependencies). I handle those manually.

### 3. Documentation That Doesn't Rot (Saves ~2 hrs/project)

I hate writing docs. Clients hate paying for them. Agent compromise:

```
Post-merge hook triggers on main branch:
1. Detect changed files (git diff --name-only HEAD~1)
2. For each changed public interface:
   - Read old + new version
   - Generate/update JSDoc/TSDoc/YARD comments
   - Update README sections referencing changed APIs
   - Generate CHANGELOG entry (conventional commits format)
3. Open PR with title "chore(docs): sync documentation for [scope]"
```

Review takes 5 minutes. The docs actually stay current because they're coupled to the merge event, not my memory.

### 4. Client Comms Without Context Switching (Saves ~3 hrs/week)

Every Friday, a cron job runs:

```
1. Pull all GitHub activity (commits, PRs, reviews, issues closed) for client repos
2. Pull Linear/Jira tickets moved to Done
3. Generate: "Weekly Summary for [Client] - Week of [date]"
   - Shipped: [features with links]
   - In Progress: [tickets with status]
   - Blockers: [items needing client input]
   - Next Week: [priorities]
4. Send via Gmail API (threaded reply to last status email)
```

Clients think I write these Friday afternoon. I haven't typed a status update in 14 months.

## The Orchestration Layer (The Part Nobody Talks About)

Agents fail without guardrails. My orchestration is a 400-line TypeScript file that handles:

**Context Window Management**
- Chunks large codebases by dependency graph (not line count)
- Maintains a "project memory" JSON: key decisions, naming conventions, gotchas
- Injects relevant memory slices per task (reduces hallucination from ~30% to ~15%)

**Quality Gates**
- Every agent output passes through: typecheck → lint → test → build
- Failures trigger up to 2 retry loops with error context
- After 2 failures, task escalates to my review queue (Slack + Notion)

**Cost Controls**
- Daily token budget: $25 (hard stop via API key rotation)
- Per-task token caps: scaffold=150K, tests=80K, docs=40K, comms=10K
- Monthly report auto-generated; if spend > $300, I audit which task types are bloating

**Human-in-the-Loop Triggers**
- Any file matching `*secret*`, `*key*`, `*token*`, `.env*` → immediate pause
- Database migrations → pause
- Public API contract changes → pause
- Security-related code (auth, payments, PII) → pause

## The Honest Trade-off

**Agents make me faster at execution but slower at judgment.**

When I write code myself, I build mental models of the system. I know why the payment service uses idempotency keys, why the cache invalidation strategy is fragile, why the client's API design will cause N+1 queries at scale. When an agent writes 3,000 lines while I review PRs, I lose that implicit knowledge.

Twice in the past year, this bit me:
1. An agent-generated migration worked locally but deadlocked in production because I didn't
