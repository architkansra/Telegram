# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing My Mind

I spent three years treating AI coding tools as a novelty. Then I started using them deliberately, and my weekly throughput roughly doubled. Not because the AI writes perfect code—it doesn't—but because I stopped spending my best hours on the boring 60%.

Here's the system I landed on after a lot of trial and error.

## The Workflow That Actually Works

**1. Use AI for the first draft, never the final version.**

When I get a ticket, I spend five minutes writing a spec in plain English. What does this endpoint do? What are the edge cases? What's the expected shape of the response? Then I paste that spec into Claude or Copilot and ask for an implementation.

The key insight: I'm not asking it to "write code." I'm asking it to translate my spec into syntax. That distinction matters because it puts me in the reviewer role, not the typist role.

**2. Keep a "skeleton" prompt template.**

I maintain a text file with my standing instructions:

```
Stack: Node.js 20, TypeScript strict mode, Prisma ORM, Jest for tests.
Style: Functional where possible, explicit error handling, no implicit any.
Pattern: Controller → Service → Repository. Tests live next to source files.
```

I paste this at the top of every new conversation. It takes ten seconds and eliminates the "why did it use Express patterns in my Fastify app" problem.

**3. Ask for tests first, then implementation.**

This is the single highest-leverage habit I've found. I prompt: "Write failing tests for this spec. Don't write implementation yet." Once the tests exist and I've reviewed them, I follow up with: "Now implement to make these pass."

The tests become my contract. I rarely catch logic bugs now because the AI has to satisfy assertions I already approved.

## Where I Actually Save Time

- **Boilerplate**: CRUD endpoints, DTOs, migration files. Easily 4-5 hours per week.
- **Regex**: I describe the pattern in English, get three candidate expressions, test them against sample strings. What used to take 30 minutes takes 4.
- **Refactoring**: "Convert this callback-based module to async/await, preserving all error paths." I review the diff carefully, but the mechanical transformation is done.
- **Documentation**: JSDoc comments generated from the code, then edited for accuracy. Saves roughly an hour per PR.

## Where I Don't Use It

**Architecture decisions.** AI is great at "how do I build X" but mediocre at "should I build X this way." It will confidently generate a microservices architecture for a problem that needs a single function. I decide the shape; AI fills in the details.

**Performance-critical paths.** I once had it optimize a hot loop, and it introduced a subtle bug with floating-point accumulation that would have taken weeks to surface in production. Now I write performance-sensitive code by hand and benchmark it.

**Security review.** I use AI to *generate* code, never to *approve* it. Authentication flows, input validation, and authorization checks get manual review every single time.

## The Honest Trade-off

The biggest risk isn't bad code. It's **skill atrophy**. After six months of heavy AI use, I noticed I was slower writing raw SQL from scratch. My muscle memory for certain patterns had degraded.

My fix: one "no-AI" day per week where I write everything by hand. It's slower, but it keeps the fundamentals sharp. Think of it like a musician practicing scales without a metronome—deliberate and slightly uncomfortable.

## Numbers From My Last Quarter

- Average PR size: down 40% (smaller, more focused changes)
- Review cycle time: down from 2.1 days to 0.8 days
- Bugs escaping to staging: roughly flat (slight decrease)
- Time spent on tests: up (I write more tests now because generation is cheap)

## Getting Started

If you're new to this, don't boil the ocean. Pick one low-stakes task—maybe writing unit tests for an existing module—and use AI for that exclusively for two weeks. Build the habit of reviewing every line before accepting it. Once the review habit is automatic, expand to boilerplate, then refactoring, then greenfield features.

The developers who struggle with AI tools are the ones who treat them as oracles. The ones who thrive treat them as very fast, very confident junior developers who need supervision.

That's the whole game.
