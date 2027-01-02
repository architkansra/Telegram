# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend three hours on a feature that now takes ninety minutes. The difference isn't magic—it's a specific workflow I've refined over hundreds of pull requests. Here's exactly what works, what doesn't, and the one trade-off nobody talks about.

## My Actual Workflow

**Step 1: Write the test first, then ask AI to make it pass.**

```python
# I write this
def test_calculate_shipping_handles_international_rates():
    order = Order(items=[Item(weight_kg=2.5)], destination="DE")
    assert calculate_shipping(order) == 18.50

# AI writes this
def calculate_shipping(order: Order) -> float:
    base_rate = 5.00
    per_kg = 2.50
    international_multiplier = {"DE": 1.5, "FR": 1.4, "JP": 2.0}
    multiplier = international_multiplier.get(order.destination, 1.0)
    total_weight = sum(item.weight_kg for item in order.items)
    return round((base_rate + per_kg * total_weight) * multiplier, 2)
```

This reverses the usual "AI writes code, I verify" loop. I define the contract; AI fills in the implementation. Cuts review time because the test *is* the spec.

**Step 2: Use a context window that actually fits.**

I keep a `context.md` file in every project root:

```markdown
# Project Context for AI

## Stack
- FastAPI + SQLAlchemy 2.0 + PostgreSQL 15
- Pydantic v2 for validation
- pytest + httpx for testing

## Conventions
- Repository pattern for data access
- Dependency injection via FastAPI's Depends()
- No ORM models in API responses—always Pydantic schemas
- Error handling: custom exceptions + global exception handler

## Current Sprint
- Adding idempotency keys to payment endpoints
- Migrating from stripe-python 5.x to 7.x
```

Paste this into the chat at session start. Saves 15 minutes of re-explaining architecture every time.

**Step 3: The "diff review" habit.**

Never accept a file rewrite blindly. I use this git alias:

```bash
git config --global alias.ai-diff 'diff --color=always HEAD~1..HEAD -- "*.py" | less -R'
```

After AI makes changes, I run `git ai-diff` and read every line. Caught a subtle bug last week where AI changed `datetime.utcnow()` to `datetime.now(timezone.utc)` in a codebase that stored naive UTC—broke three downstream comparisons.

## Tools That Earn Their Keep

| Tool | Monthly Cost | What I Use It For |
|------|-------------|-------------------|
| Cursor Pro | $20 | Inline edits, Cmd+K refactoring, test generation |
| GitHub Copilot Chat | $10 | Explaining legacy code, regex writing, SQL queries |
| Claude 3.5 Sonnet (API) | ~$15 | Large refactors, architecture decisions, documentation |
| Sourcegraph Cody | Free tier | Cross-repo search, "where is this function called?" |

Total: ~$45/month. My billable rate makes that pay for itself in one saved hour.

## The One Trade-Off Nobody Mentions

**AI makes me worse at reading unfamiliar codebases.**

When I rely on "explain this function" for three months straight, my ability to trace execution paths manually atrophies. I noticed this during a production incident where the AI tool was down—I stared at a 200-line service class for twenty minutes before the call stack clicked.

My fix: one day per week, **no AI allowed**. Just me, grep, and the debugger. Feels slow. Keeps the muscle memory alive.

## Concrete Numbers From My Last 50 PRs

- Average PR size: 340 lines changed (was 180 pre-AI—AI encourages bigger refactors)
- Review cycles: 1.2 per PR (was 2.8—tests catch what reviewers used to)
- Time from "pick up ticket" to "merge ready": 4.3 hours (was 8.7)
- Bugs found in production: 2 (was ~6 per 50 PRs)

The bug rate dropped because I write more tests now—AI makes test generation trivial, so I actually do it.

## What I Still Do Myself

- Database migration scripts (one wrong `ALTER TABLE` locks production)
- Authentication/authorization logic (security boundaries need human intent)
- Public API contract changes (breaking changes require product discussion)
- Performance-critical paths (AI doesn't know your specific load profile)

## Start Small This Week

Pick **one** repetitive task: writing parametrized tests, generating repository boilerplate, converting JSON to Pydantic models. Automate just that. Measure the time. Expand from there.

The goal isn't "AI writes my code." The goal is "I spend my time on the decisions that require judgment."---  

*This article is an evergreen backup. It contains no dates, time references, or timely events.*
