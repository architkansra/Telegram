# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I started experimenting with AI agents six months ago because I was drowning in repetitive tasks. Not the fun coding parts—the boilerplate, the documentation, the endless back-and-forth emails clarifying requirements. The work that pays the bills but doesn't build the portfolio.

Now two agents handle roughly 40% of my billable hours. Here's the setup, the numbers, and where it still falls short.

## The Stack That Actually Works

**Primary agent: Cursor with custom rules** — I feed it my component library, TypeScript configs, and a 200-line `.cursorrules` file that encodes my team's conventions. It writes ~60% of new feature code, ~80% of tests, and 100% of migration scripts.

**Secondary agent: A GPT-4o wrapper I built for client communication** — It drafts status updates, translates technical decisions into business language, and generates those "here's what we accomplished this week" emails that clients actually read. Saves me 3-4 hours weekly.

**The glue: A simple n8n workflow** — Triggers on GitHub PRs, runs the test suite, posts results to Linear, and pings me only when something fails. Zero manual status checking.

## Concrete Results

| Task Category | Before Agents | After Agents | Time Saved |
|---------------|---------------|--------------|------------|
| Boilerplate components | 2-3 hrs | 20-30 min | ~2 hrs |
| Unit test coverage | 4-5 hrs | 45 min | ~3.5 hrs |
| Client status emails | 3-4 hrs | 30 min | ~3 hrs |
| Migration scripts | 1-2 hrs | 10 min | ~1.5 hrs |
| **Weekly total** | **~15 hrs** | **~3.5 hrs** | **~11.5 hrs** |

My rate didn't change. I just deliver the same output in fewer billed hours, which means I can take on more interesting projects—or actually take weekends off.

## The Prompt Patterns That Matter

Most people treat agents like chatbots. I treat them like junior devs who need extremely specific instructions.

**For code generation, I use this structure:**

```
Context: [relevant files, 50-100 lines max]
Task: [one specific outcome]
Constraints: [naming conventions, error handling patterns, test requirements]
Anti-patterns: [what NOT to do—e.g., "don't create new utility files, use existing ones in src/lib"]
Verification: [how I'll check it works—usually "run npm test && npm run lint"]
```

**For client comms, the wrapper uses a system prompt that includes:**

- My actual voice samples (3-4 past emails)
- The client's business context (industry, team size, technical literacy)
- Forbidden phrases ("synergy," "leverage," "circle back")
- Required structure: win → metric → next step → blocker (if any)

## The Honest Limitation

Agents hallucinate architecture decisions.

Last month, the Cursor agent introduced a custom state management pattern in a React project because "it follows modern patterns." It worked, passed tests, looked clean. Two weeks later, the client's lead dev flagged it during code review: "Why not use Zustand like the rest of the codebase?"

I had to refactor three components. Cost me 2.5 hours—eating most of that week's savings.

**The fix:** I added a hard constraint to `.cursorrules`: "Never introduce new patterns. Only use patterns already present in the codebase. If unsure, ask."

Agents don't know your codebase's history. They only see current state. That context gap is where subtle technical debt enters.

## What I Won't Delegate

- **API design decisions** — The agent suggests REST endpoints; I decide the contract
- **Database schema changes** — Too much downstream risk
- **Pricing conversations** — Clients pay for my judgment, not my typing speed
- **Code reviews for junior devs** — Mentoring requires human nuance

## Starting Point If You're Curious

1. Pick **one** repetitive task you do weekly (test writing, migration scripts, changelog generation)
2. Build a focused agent for *only* that task—generic agents fail
3. Measure time for two weeks before and after
4. If you save <30%, kill it. The maintenance overhead isn't worth it.

My n8n workflow took 4 hours to build. It saves 30 minutes weekly. Break-even at 8 weeks. Worth it.

The Cursor setup took 20 hours across two weeks (writing rules, iterating on prompts, fixing hallucinations). Break-even at 3 weeks. Very worth it.

The client comms wrapper took 6 hours. Break-even at week 2. But it requires weekly prompt tuning as clients change.

**Bottom line:** Agents multiply output on well-defined, bounded tasks. They amplify chaos on ambiguous work. Draw the line clearly, and you get leverage. Blur it, and you get technical debt you'll pay for later.
