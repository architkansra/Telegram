# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Breaking Things)

I've been writing software for about nine years, and for the last couple of years I've had an AI assistant open in a tab next to every editor I use. I'm not a convert who thinks AI is going to replace developers. I'm a skeptic who got convinced by measuring it. Last quarter I tracked my time on two similar-sized features—one built mostly without AI, one with AI in the loop—and the AI-assisted one took roughly 38% less calendar time. Not 10x. Not 2x. About a third. That's the honest number, and it's enough to matter.

Here's exactly how I use these tools, where they earn their keep, and where they've cost me hours.

## The three tasks where AI genuinely saves me time

**1. Reading unfamiliar code.** I spend a huge chunk of my week navigating codebases I didn't write. Pointing an AI at a directory and asking "what does the data flow look like from the API boundary to the database?" gets me a map in minutes instead of an hour of grep and console.log. The output is sometimes wrong about details, but it's almost always right about structure, and structure is what I need first.

**2. Boilerplate and glue.** DTOs, mapping functions, CRUD endpoints, test scaffolding, migration files. The stuff that isn't interesting. I'll describe the shape of the data in plain English and let the model draft it, then I review. This alone probably accounts for most of my 38% savings. The key word is *review*—I never commit model output I haven't read line by line.

**3. Error triage.** Pasting a stack trace and asking "what are the three most likely causes?" turns out to be surprisingly effective. Not because the model knows my system, but because it's seen ten thousand variations of the same exception. I treat its answers as a checklist, not a diagnosis.

## What I stopped using AI for

Two things burned me enough that I stopped.

First, **architecture decisions.** I once asked a model to recommend a state management approach for a moderately complex React app. It gave me a confident, well-reasoned answer that was subtly wrong for my constraints—specifically, it ignored the fact that I needed to support offline sync. I spent two days implementing before realizing the mismatch. Models are great at pattern-matching solutions to problems; they're bad at knowing which constraints in *your* system actually matter. I now make architecture calls myself and use AI to stress-test them afterward.

Second, **security-sensitive code.** Auth flows, token handling, input validation, anything touching user data. The model produces code that *looks* correct—properly indented, reasonable variable names, familiar patterns. But I've caught subtle issues: a comparison using `==` instead of a constant-time compare, a JWT validation that didn't check expiry, a SQL query built with string interpolation in one branch. These are exactly the kinds of bugs that pass review because they look right. I write security-critical code by hand and run it through a separate review pass.

## My actual workflow

I keep three windows open: the editor, a terminal, and an AI chat. The pattern I've settled into:

1. **Describe the task in one or two sentences** before touching any code. If I can't explain what I'm building clearly, the model can't help me, and honestly I probably don't understand it yet either.
2. **Ask for a plan, not code.** "Give me the steps to implement this, not the implementation." I review the plan, adjust, *then* ask for code generation task by task.
3. **Generate small chunks.** Never "write the whole feature." One function, one component, one test file at a time. Small outputs are easier to review and easier to discard when they're wrong.
4. **Run tests immediately.** Every generated snippet goes through the test suite before I move on. Not because the code is usually broken—it's usually fine—but because "usually fine" is how bugs accumulate.
5. **Commit in small increments** with messages describing what I verified, not what the model wrote. "Add user lookup with cache; tests pass" is a useful commit. "AI-generated user service" is not.

## The tools I use and what I pay for

I'm not loyal to any single provider, but I've settled on a stack that works:

- **Cursor** for in-editor completion and inline edits. The tab-completion is where the real speed is—finishing repetitive patterns, filling in switch cases, completing test assertions. About $20/month.
- **Claude** (the chat interface) for planning, code review, and explaining unfamiliar code. I paste files into it rather than using API integrations because I want control over what context it sees.
- **Copilot** still runs in my editor as a backup autocomplete. Redundant, but when Cursor's suggestions stall, Copilot sometimes fills the gap. About $10/month.

Total spend: roughly $30/month. The 38% time savings on a single mid-sized feature pays for that many times over. The honest caveat: I'd get maybe 80% of the benefit from just one of these tools. The second and third are marginal. If I had to cut to one, I'd keep the editor autocomplete—it's the highest-leverage piece.

## Where it slows me down

Here's the trade-off nobody talks about: **reviewing AI-generated code takes real cognitive effort, and it's a different kind of effort than writing.** When I write code, I'm building a mental model incrementally. When I review generated code, I'm reverse-engineering someone else's decisions—and that someone is a system that doesn't have intentions. I've caught myself approving code I didn't fully understand because it looked right and the tests passed. That's a dangerous habit.

My fix is a rule I borrowed from a colleague: **if I can't explain why a line exists, I don't merge it.** That single rule has saved me from at least three subtle bugs in the last few months. It also means some AI-assisted PRs take longer to review than hand-written ones would have. Net, I'm still ahead. But it's not free.

## A concrete example

Last month I needed to add pagination to an existing list endpoint. The endpoint already had filtering and sorting. The work was: parse new query params, validate them, apply to the query builder, return total count in the response envelope, update the client SDK, add tests.

Without AI, I'd estimate about six hours: an hour reading the existing code, two hours implementing across backend and SDK, two hours writing tests, an hour debugging edge cases.

With AI: I spent about twenty minutes in chat getting the model to explain the existing query builder's extension points. Then I generated the backend changes in three small chunks, each reviewed and tested. The SDK update was mostly mechanical autocomplete. Tests were generated from my description
