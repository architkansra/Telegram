# Developer productivity with AI

# Developer Productivity with AI: What Actually Moved the Needle in My Workflow

I spent six months instrumenting my own coding sessions before drawing any conclusions about AI-assisted development. Not because I'm skeptical — I use AI tools daily — but because "productivity" is one of those metrics people throw around loosely, and I wanted numbers I could trust.

Here's what I found, what broke my assumptions, and the specific workflow changes that stuck.

## The Measurement Setup

I tracked three things across roughly 200 working sessions:

- **Time from ticket to PR** (not including code review wait time)
- **Cognitive load rating** — a 1-10 self-assessment I logged before and after each major coding block
- **Defect rate** — bugs found in my own code within 72 hours of merging

Baseline period: 6 weeks of normal work, no AI assistance by choice. I did this to establish a clean comparison. Not everyone needs to do this, but if you want to know whether a tool helps *you* specifically, you need a before.

## Where AI Genuinely Helped

### Boilerplate and scaffolding

This is the least controversial win. Generating CRUD endpoints, form handlers, test fixtures, and config files cut roughly 35% of time on tasks I'd classify as "mechanical." I'm working primarily in TypeScript/Node with a PostgreSQL backend, and the savings are most pronounced when the pattern is familiar but tedious to type.

My specific setup: I use an editor-integrated assistant for inline suggestions and a chat interface for larger scaffolding tasks. The distinction matters. Inline completion works when I already know the shape of what I want. Chat works better when I'm describing a structure and letting the model propose it.

### Test coverage gaps

I started prompting for test cases in a specific way that worked well:

```
Given this function [paste code], write edge-case tests 
for: null inputs, boundary values, and error paths. 
Use [test framework] with [assertion style].
```

This produced tests that covered roughly 80% of what I'd have written manually, in about a quarter of the time. The remaining 20% — tests that encode business logic assumptions or domain-specific invariants — still required my judgment. AI doesn't know your domain rules unless you tell it.

### Debugging with context

When I paste a stack trace plus the relevant code into a chat interface, I get a useful hypothesis within seconds. Not always the correct diagnosis, but usually a reasonable starting point that saves me from opening six files I didn't need to look at. The key is providing enough context — the full error, the function, and what I expected to happen. Vague inputs produce vague help.

### Code review preparation

Before submitting a PR, I run my diff through a model with a specific prompt: "Review this diff for logic errors, naming inconsistencies, and missing error handling. Don't suggest style changes — focus on correctness." This catches maybe 2-3 real issues per PR that I would have missed. It's not a replacement for human review, but it's a useful first pass.

## Where It Didn't Help (or Made Things Worse)

### Architecture decisions

I tried using AI to explore system design trade-offs. The output was fluent and confident, but it consistently missed constraints specific to my situation — existing infrastructure, team skill levels, legacy system dependencies. I found myself spending more time correcting and filtering suggestions than I would have spent thinking through the problem myself. Architecture remains stubbornly human work.

### Complex debugging with multiple interacting systems

When a bug spans a frontend state manager, an API layer, a caching layer, and a database trigger, AI assistance became a liability. The model would confidently identify one component as the source, I'd chase that lead, find nothing, and lose 20-30 minutes. Manual debugging with breakpoints and logging remained faster for these cross-cutting issues.

### Learning unfamiliar codebases

I tested whether AI could help me navigate a new large codebase by asking questions about its structure. The answers sounded plausible but contained subtle hallucinations — function names that didn't exist, relationships between modules that were wrong. I ended up trusting grep and the call graph more than AI-generated explanations.

## The Workflow I Settled On

After the measurement period, my stable workflow looks like this:

**Start of session:** I describe the task to myself in a comment block before touching code. This is non-negotiable. Without this step, I use AI to generate code I don't fully understand, and the defect rate climbs.

**During implementation:**
1. I write the function signature and docstring myself — this forces me to commit to an interface
2. I use inline completion for the implementation body
3. I review every suggestion character by character before accepting
4. I write tests myself for business logic; I use AI for edge cases and fixtures

**Before committing:**
1. I run my diff through a review prompt
2. I check that I can explain every line of generated code to a colleague without notes
3. If I can't explain it, I rewrite it

This last rule is the one that matters most. If code appears in my PR that I can't defend, it doesn't belong in my PR.

## The Honest Trade-Off

The thing nobody tells you about AI-assisted coding: it shifts your bottleneck from *typing* to *reviewing*. You produce code faster, but you spend more mental energy evaluating whether that code is correct. For me, the cognitive load rating during coding actually increased by about 1.5 points on average, even though time-to-PR decreased by 25-30%.

What this means practically: I need more recovery time between coding blocks. I used to be able to do 4-5 hours of focused implementation work in a day. Now I cap it at 3 hours, because the reviewing and validating is genuinely tiring in a different way than writing was.

This isn't a dealbreaker for me — the throughput gain is real, and the defect rate stayed flat (meaning I'm not shipping more bugs just to move faster). But if your work already feels cognitively saturated, adding AI assistance might not feel like a gift. It might just change *what* exhausts you.

## Specific Tools and Prompts Worth Stealing

For anyone reading this who wants to experiment:

- **Scaffolding prompt:** "Create a [framework] module that handles [specific responsibility]. Include input validation, error types, and a factory function for testing. No business logic — just structure."

- **Test prompt:** "Write tests for [function] covering these specific cases: [list them]. Assert exact return values, not truthy checks. Mock external dependencies at [boundary]."

- **Review prompt:** "This diff is going to production. Find: (1) logic errors, (2) unhandled error paths, (3) variable names that don't match their contents, (4) missing null checks on external data."

- **Debug prompt:** "Here is the error: [paste]. Here is the function: [paste]. Here is what I expected: [describe]. What are the 3 most likely causes, ranked by probability?"

## What I'd Tell Someone Starting Out

If you're beginning to integrate AI into your development workflow:

Start with the lowest-risk, highest-reward use case — boilerplate generation and test fixtures. Measure your time on these tasks for two weeks before and after. Be honest about whether you're actually faster or just feel faster.

Build the habit of explaining generated
