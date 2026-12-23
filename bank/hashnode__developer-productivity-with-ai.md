# Developer productivity with AI

# How I Cut My Development Cycle Time in Half Using AI Tools (Without Shipping More Bugs)

I've been writing code professionally for about eight years now, and for most of that time, my workflow looked like this: read a ticket, stare at the screen, Google error messages, copy-paste from Stack Overflow, debug for an hour, commit, repeat. It worked. It was slow, but it worked.

About a year ago, I started using AI coding assistants seriously — not as a novelty, but as actual tools integrated into my daily workflow. The results were measurable and surprising. My average cycle time for a feature — from ticket pickup to merge — dropped from roughly six days to about three. And my bug rate, measured by post-merge defects caught in QA or production, actually went down, not up.

Here's exactly what changed, what didn't, and where I think most developers get this wrong.

## The Setup: What I Actually Use

I use three tools in combination. Not ten. Three.

**Cursor** as my primary IDE. I switched from VS Code, which took about a week to get comfortable with. The inline chat and the codebase-aware context are the features that matter most to me. Tab-completion is nice; asking "where is this function called and what does it return" without leaving the file is what actually saves time.

**Claude Code** for terminal-heavy tasks. When I need to refactor across multiple files, generate migrations, or reason about a complex dependency chain, I use the CLI agent. It can see the whole repo and make coordinated changes. I review every diff before committing.

**A code review bot** (I use CodeRabbit) integrated into GitHub PRs. This catches the small stuff — unused imports, missing null checks, inconsistent naming — so I can focus human review time on architecture and logic.

That's it. I deliberately don't use AI for everything. More on that below.

## Where I Actually Save Time

Let me be specific about the numbers, because vague claims like "I'm way more productive" are useless.

### 1. Boilerplate and scaffolding: 70% time reduction

Creating a new API endpoint in my stack (Express, TypeScript, Prisma) used to take about 45 minutes. That includes the route, controller, service, validation schema, error handling, and tests. Now I describe the endpoint in a prompt, review the generated code, adjust the parts that don't match our patterns, and I'm done in about 12 minutes.

The trick is that I have a well-defined pattern. AI is terrible at inventing architecture from scratch but excellent at replicating a pattern you show it. I keep a "golden path" example file — a reference implementation of a complete endpoint — and paste it into context every time. The model matches the pattern almost perfectly.

### 2. Debugging: 50% time reduction

This one surprised me. I expected AI to help with writing code, not finding bugs. But the biggest time sink in debugging was never the fix — it was reproducing and understanding the problem. AI is genuinely good at reading a stack trace, looking at the relevant code, and saying "this null check is missing because the user object isn't populated until after the async call." That's the kind of reasoning that takes me 20 minutes of manual tracing and takes the model about 10 seconds.

I still verify the diagnosis. The model is wrong maybe 15% of the time, usually by pointing at a plausible-but-incorrect cause. But even being wrong is useful — it narrows the search space.

### 3. Tests: 60% time reduction

I'll be honest: I used to write tests reluctantly. Not because I don't value them, but because writing the 50th test for "does this endpoint return 404 when the resource doesn't exist" is mind-numbing work.

Now I generate tests from the implementation, then review them for correctness. The generated tests are surprisingly thorough — they often catch edge cases I wouldn't have thought of, like malformed UUIDs in query parameters or empty arrays in bulk operations. I do have to fix about one in five tests that assert incorrect behavior, but even with that overhead, it's dramatically faster.

### 4. Code review: 40% time reduction

The review bot catches mechanical issues before I even look at the PR. By the time I review, I'm only looking at logic, naming, and architecture. This doesn't make me faster at reading code — it makes the review more focused, which indirectly speeds up the whole team.

## Where I Do NOT Use AI

This is the part most productivity articles skip, and it's the most important.

**System design and architecture decisions.** I tried letting AI propose a data model for a multi-tenant SaaS feature. It gave me a standard, reasonable, completely generic answer. It didn't account for our specific constraints: the way our billing system integrates, the fact that our largest customer has 50,000 users, or the regulatory requirement that data must be region-isolated. Architecture requires understanding constraints that aren't in the codebase.

**Security-sensitive code.** Authentication flows, authorization checks, cryptographic operations. I write these by hand, carefully, and then have a human security review. AI models are trained on code that contains security vulnerabilities, and they will confidently generate code with the same patterns. I've seen generated JWT validation that looked correct but didn't check the algorithm header — a classic vulnerability.

**Anything I can't verify.** If I don't understand the code well enough to review it, I can't use AI to write it. This sounds obvious, but it's easy to slide into a pattern where you accept generated code because it "looks right" and move on. That's how you accumulate technical debt fast.

## The Honest Limitation

Here's the trade-off nobody talks about: AI-assisted development makes you faster at producing code, which means your bottleneck shifts to review and deployment. My PRs got bigger because I could generate more code per session. Bigger PRs are harder to review, which meant my teammates became the bottleneck.

The fix wasn't more AI — it was discipline. I started limiting myself to one logical change per PR, even if the AI could generate five. I started writing the PR description by hand, explaining not just what changed but why, because the AI's auto-generated descriptions were technically accurate but lacked the context that makes review possible.

Speed without discipline just moves the bottleneck downstream.

## What I'd Tell a Developer Starting Today

Start with one tool, not three. Pick the one that fits your workflow — if you live in the IDE, start with Cursor or Copilot. If you do a lot of terminal work, try Claude Code. Use it for two weeks on real tasks, not toy projects, before deciding it doesn't work.

Keep a reference file. The biggest unlock for me was having a "golden path" implementation that the AI could pattern-match against. Without it, you get generic code. With it, you get code that looks like yours.

And measure. Before I started, I tracked cycle time for two weeks. After, I tracked again. Without numbers, "I feel more productive" is just a feeling, and feelings are wrong about productivity more often
