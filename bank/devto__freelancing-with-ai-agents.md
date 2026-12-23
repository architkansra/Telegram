# Freelancing with AI agents

# How I Run a Solo Freelance Practice With AI Agents (And Where It Still Bites Me)

Last month I shipped a client's internal dashboard in nine days. Six months ago that same scope would have taken me three weeks. The difference wasn't a new framework or a lucky week. It was a small stack of AI agents I wired into my workflow, each with one boring, well-defined job.

I'm not talking about "ask ChatGPT to write code." I mean actual agents: systems that take a task, use tools, check their own work, and hand back a result I can review. Here's the setup that stuck, the numbers behind it, and the one place it still costs me time.

## The three agents that earn their keep

I work mostly in TypeScript and Python for small B2B clients. My stack is deliberately cheap and replaceable.

**1. The proposal agent.** When a lead comes in, I paste the thread into a Claude project that has my rate card, past proposals, and a checklist of questions I always ask. It drafts a scope document, flags missing requirements, and suggests a price based on my historical hours-per-feature data. I still rewrite the tone, but the skeleton saves me 60-90 minutes per proposal. At my rate, that's real money on a 40% close rate.

**2. The codegen agent.** I use Aider in my terminal, pointed at the repo, with a strong system prompt that says "prefer small diffs, never add dependencies without asking, always add a test." It handles the mechanical work: CRUD endpoints, form validation, database migrations, Storybook stories. I review every diff in `git diff` before committing. On a typical feature, it writes about 70% of the lines and I write the other 30% — the glue, the edge cases, the naming.

**3. The review agent.** A separate pass using Claude Code with a read-only prompt: "find bugs, security issues, missing tests, and anything that contradicts the spec." It runs after I think I'm done. It catches roughly one real issue per feature — usually a missing auth check or an unhandled null. That's the highest ROI agent of the three.

## The workflow, step by step

1. Scope the feature in plain English in a `spec.md` file in the repo.
2. Ask the codegen agent to implement it in a feature branch, one small chunk at a time.
3. Run the tests. If they fail, paste the failure back to the agent. Repeat until green.
4. Run the review agent. Fix what it flags.
5. Write the commit message myself. Deploy. Bill the client.

Total time on a mid-size feature: about 4 hours, down from 10-12. I bill the same hourly rate. The client gets faster delivery; I get the margin.

## What I stopped doing

I stopped using agents for anything client-facing that needs judgment. No agent writes my emails to clients. No agent estimates deadlines. No agent decides scope cuts. Those are the moments where a wrong word costs a relationship, and the agent has no skin in the game.

I also stopped trying to make one "do everything" agent. A generalist agent with 40 tools is worse than four specialists with 5 tools each. Narrow scope, narrow prompt, narrow tool set. That's the whole game.

## The honest limitation

Agents hallucinate confidently, and the failure mode is invisible until it isn't. Three times this year I've merged code that passed tests but did the wrong thing in production — once an off-by-one in a billing calculation that undercharged a client by $340. The tests were green because the agent wrote tests that asserted its own buggy logic. I caught it in a manual review of the diff, which is why I still read every line.

My rule now: agent-written tests are a starting point, not proof. I add at least one test myself for any code path that touches money, auth, or data deletion. That single rule has prevented two more incidents.

The other cost is token spend. My monthly bill across providers runs about $180. That's cheap compared to the hours saved, but it's not zero, and it scales with client count. If I doubled my roster without changing the setup, I'd hit $400/month and start noticing.

## If you're starting tomorrow

Don't buy a platform. Pick one repetitive task you do weekly — proposal drafting, boilerplate CRUD, PR review notes — and build one agent for it using whatever you already have access to. Measure time saved for two weeks before adding a second. The compounding comes from discipline, not from the number of agents.

The leverage is real. So is the risk. The freelancers who do well with this aren't the ones who automate the most; they're the ones who know exactly which 30% of the work still needs a human, and protect it.
