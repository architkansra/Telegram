# Developer productivity with AI

# How I Cut My Feature Delivery Time From Two Weeks to Four Days Using AI

I've been writing production code for nine years. For most of that time, my feature cycle looked the same: a week of focused coding, then a week of debugging, review feedback, and rework. I accepted that rhythm as the cost of building software.

That changed when I stopped treating AI as a autocomplete tool and started treating it as a collaborator with a specific job description.

Here's the exact workflow I use now, the tools, the numbers, and the one place where it still falls apart.

## The Setup

My stack is unremarkable: a React frontend, a Node API, PostgreSQL, deployed on a single VPS. The tools that matter for this discussion:

- **Cursor** as my editor (I switched from VS Code; the diff is smaller than people claim)
- **Claude** for architectural reasoning and code review
- **Copilot** still running in the background for line-level completion
- **Aider** for multi-file refactors I don't want to do by hand

I tried all-in-one "AI IDE" solutions. None of them beat the combination above for my codebase size.

## The Four-Day Cycle

**Day one: scoping and scaffolding.** I write a plain-text spec in a markdown file. Not Jira. Not a ticket. A file with headers: "What," "Why," "Constraints," "Open questions." I paste that into Claude and ask it to identify gaps. It usually finds two or three things I missed. Then I ask it to generate the file structure and empty function signatures. I don't accept the implementation yet. Just the skeleton.

**Day two: implementation.** This is where Cursor earns its keep. I work through each function, accepting completions where they match my intent and rejecting where they don't. The key discipline: I never accept a completion longer than eight lines without reading it. That single rule prevents most of the subtle bugs people complain about with AI-generated code.

**Day three: review and tests.** I run the code, break it, fix it. Then I paste the diff into Claude and ask specifically: "What edge cases does this miss?" That question is better than "review my code." It forces concrete answers. I've caught null handling issues, race conditions in a webhook handler, and a subtle off-by-one in pagination logic this way.

**Day four: refactor and ship.** Aider handles the boring part. I tell it what to rename, what to extract, what to move. It does the mechanical work across files. I review the diff. Ship.

Four days instead of fourteen. That's the number. Not a marketing claim.

## Where I Lost Time Before

The biggest waste in my old workflow wasn't writing code. It was context switching between "thinking about the problem" and "fighting the editor." AI collapsed that gap. When I'm in flow, the completions keep up. When I'm stuck, I stop and ask a question instead of staring at a blank function for twenty minutes.

The second biggest waste was review cycles. My PRs used to come back with "this should be split into two functions" and "you missed the case where X is null." Now those issues are caught before the PR exists.

## The Honest Limitation

Here's where it breaks: greenfield architecture.

When I'm designing a system I've never built before — a new data model, a novel integration pattern, a concurrency strategy — AI tools are actively harmful. They generate plausible-looking structures that encode assumptions I didn't make. I've spent entire afternoons unwinding AI-generated abstractions that looked clean but didn't fit the actual problem. Now I write the architecture myself, by hand, on paper. Only after I have the shape do I let AI fill in the bodies.

The tool is a junior developer with infinite stamina and no taste. That's not an insult. It's a description of what it's good at and what it isn't. Used as a senior partner, it will mislead you. Used as a fast, tireless implementer of your decisions, it's the best productivity tool I've adopted in a decade.

## What I'd Tell a Colleague Starting Today

Pick one tool. Not five. Learn its failure modes before expanding. Write specs as text files, not tickets. Never accept long completions blindly. Keep architecture human. Let the machine do the typing.

That's it. The rest is practice.
