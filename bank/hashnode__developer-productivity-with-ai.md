# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Fooling Myself)

I resisted AI coding tools for about a year. Not out of principle — out of laziness. I didn't want to learn another workflow, and I was skeptical of the hype. Then a deadline compressed from six weeks to three, and I gave in. I've now used AI assistants daily for over a year across a backend service, a React frontend, and a small CLI tool. Here's what genuinely changed my output, what didn't, and where I still refuse to use it.

## The Setup

My primary stack: Python 3.11 (FastAPI), TypeScript (React 18), PostgreSQL, deployed on AWS. The AI tools I use regularly:

- **GitHub Copilot** (inline completions, $10/month)
- **Cursor** (AI-first editor, Pro tier)
- **Claude** via the API and web interface for architecture conversations and code review

I use them in different ways for different tasks. That distinction is the whole point — treating them as interchangeable is the first mistake most developers make.

## Where AI Genuinely Multiplies My Output

### 1. Boilerplate and glue code: ~3x faster

Writing Pydantic models from a JSON schema, converting a dict to a dataclass, generating SQLAlchemy migrations, scaffolding a new FastAPI router — these are tasks where I already know exactly what the output should look like. I just don't want to type it.

With Copilot inline completions, I write the function signature and a docstring, hit Enter, and tab through the implementation. For a typical CRUD endpoint with validation, error handling, and logging, this drops from ~15 minutes to ~4 minutes. The code is rarely wrong because the pattern is well-established and my docstring constrains the output tightly.

**Key tactic:** Write the docstring *first*, with explicit input/output types and edge cases. The AI quality scales directly with how specific your comment is. "Handle the case where the user doesn't exist" produces garbage. "Raise HTTPException(404) if user_id not in db; return UserResponse with fields id, email, created_at" produces something I'd write myself.

### 2. Test generation: ~2x faster, but requires discipline

I paste a function into Claude with the prompt: "Write pytest tests covering the happy path, empty input, and one boundary error. Use parametrize where it reduces duplication." I get back tests that are 70% usable. The remaining 30% needs adjustment — usually the fixtures are slightly wrong, or the mock patches the wrong module path.

The real value isn't speed here. It's *coverage discipline*. I would never write 12 parametrized edge cases by hand for a utility function. With AI, I do, because the cost is 30 seconds of review instead of 20 minutes of writing. My test coverage went from ~65% to ~88% on the backend over four months. Bugs caught in CI went up; bugs caught in production went down.

### 3. Explaining unfamiliar code: enormous time saver

This is underrated. When I inherit a module or need to modify a library I didn't write, I paste the file into Claude and ask: "What does this function do, what are its side effects, and what invariants does it assume?" In 10 seconds I get a summary that would take me 15 minutes of reading. I've yet to find a hallucination in this use case — summarizing existing code is where LLMs are most reliable.

### 4. Regex and one-off scripts: 5x faster

I write maybe one regex a week and forget the syntax every time. Now I describe what I need in English, test the generated regex against 5 sample strings, and ship it. Same for throwaway scripts — CSV transformations, log parsing, data migrations. The code is ugly but it runs once. I don't care.

## Where AI Wastes My Time

### Architecture decisions

I asked an AI to design a caching layer for a high-traffic endpoint. It produced a reasonable-sounding Redis-based solution with TTL logic and cache invalidation. It was also wrong for my use case — it assumed read-heavy traffic when my endpoint is write-heavy, and the invalidation strategy would have caused more DB load than no cache at all. I spent two hours implementing before I realized. Now I use AI to *discuss* architecture, never to *decide* it. The conversation surfaces trade-offs; the decision is mine.

### Anything requiring state across files

Inline completions and chat are both bad at maintaining consistency across a codebase. Rename a model field and the AI doesn't know about the 12 places it's referenced. I've learned to never trust AI-generated code that touches more than one file unless I manually verify every reference.

### Debugging logic errors

AI is terrible at finding bugs in logic. It will confidently suggest fixes that address the symptom, not the cause. I've learned to stop pasting stack traces and asking "what's wrong." Instead I describe the expected vs. actual behavior and ask "what assumptions could cause this discrepancy?" — that reframing gets useful hypotheses instead of wrong answers.

## The Honest Limitation

Here's the trade-off nobody talks about enough: **AI makes me faster at producing code, but it makes me slower at understanding it.**

When I write code by hand, I build a mental model as I go. Every variable name, every branch, every edge case — I've thought about it. When I tab through AI completions, I'm accepting code I haven't fully reasoned through. It works, the tests pass, but six weeks later when something breaks, I don't have the same deep understanding of that module.

My mitigation: I now require myself to read every AI-generated function line-by-line before committing, and I add a comment explaining *why* any non-obvious choice was made. This costs time — maybe 20% of the speed gain — but it's the difference between shipping fast and shipping something I can maintain.

## My Workflow Summary

1. **Start with a docstring or type signature** — never start with "write me a function"
2. **Use inline completions for boilerplate**, chat for tests and explanations
3. **Read everything before committing** — no exceptions
4. **Never use AI for architecture or cross-file refactors**
5. **Track time saved monthly** — if the number ever drops, reassess the tools

## Numbers From the Last Quarter

- Backend feature delivery: 40% faster (measured in story points completed per sprint, averaged over 3 sprints)
- Test coverage: 65% → 88%
- Time spent writing regex: essentially zero
- Time spent debugging AI-generated code: ~2 hours/week (up from ~0 before adopting AI)

Net result: positive, but not the 10x multiplier that LinkedIn influencers promise. More like 1.4x for a disciplined practitioner. That's still worth $10/month and a changed workflow.

If you're evaluating AI tools for your team, measure the *net* effect — speed gained minus bugs introduced minus maintenance debt from
