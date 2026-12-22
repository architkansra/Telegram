# Freelancing with AI agents

# How I Use AI Agents to Handle 60% of My Freelance Development Work

I didn't set out to build an AI workforce. I just got tired of writing the same boilerplate code for the third time in a week.

Six months ago, I was billing 30 hours a week on Upwork building React dashboards, Node APIs, and the occasional Python script. The work paid well—$125/hour—but the repetition was killing me. Every project started with the same folder structure, the same ESLint config, the same authentication scaffolding, the same Docker Compose file.

So I built an agent to do it.

## The Stack That Actually Works

I use three tools in combination. Nothing exotic.

**Claude Code** (the CLI, not the chat interface) handles repository-level tasks. I give it a spec document and it scaffolds the entire project: routes, middleware, tests, Docker files, GitHub Actions workflow. It reads the existing codebase first, so it matches my conventions—naming, error handling, project structure.

**Aider** runs in my terminal for surgical edits. "Add pagination to the users endpoint with cursor-based pagination, 20 per page, include total count in response header." It makes the change, runs the tests, commits. I review the diff. Merge or revert.

**Cursor** (the IDE) for the thinking work. Architecture decisions, debugging weird TypeScript errors, refactoring a service that's grown too large. I stay in the driver's seat here.

The key insight: each tool has a specific job. I don't ask Claude Code to fix a bug. I don't ask Aider to design a system. I match the tool to the task.

## My Actual Workflow

**Monday morning:** Client sends requirements for a new microservice. I spend 45 minutes writing a detailed spec—API contracts, data models, error codes, deployment targets. This is the only part I can't delegate.

**Monday afternoon:** Feed the spec to Claude Code. It generates ~2,000 lines across 30 files in about 8 minutes. I run the test suite (it writes tests too). Usually 2-3 tests fail because of edge cases I didn't specify. I fix those manually in Aider.

**Tuesday:** Integration work. The new service needs to talk to the existing auth service and message queue. Aider handles the client library updates, the shared type definitions, the contract tests. Another 2 hours.

**Wednesday-Thursday:** Business logic. The parts that require domain knowledge. I write these. The agents handle the plumbing around them—database migrations, input validation, logging, metrics endpoints.

**Friday:** Code review, documentation, deployment verification. The agents wrote the README and the OpenAPI spec. I verify them against reality.

**Total billable time:** ~12 hours for what used to take 30.

## The Numbers

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Project setup (scaffolding, config, CI) | 6-8 hours | 45 minutes |
| CRUD endpoint with tests | 2.5 hours | 20 minutes |
| Docker + deploy config | 3 hours | 15 minutes |
| Documentation (README, API docs) | 2 hours | 10 minutes |
| **Typical microservice project** | **28-35 hours** | **10-14 hours** |

I still bill the same project rate. The client gets the same deliverable—often better tested and documented. My effective hourly rate doubled.

## Where It Breaks

Here's the honest part: **agents cannot make product decisions.**

Last month, a client asked for "a notification system." The spec was vague. I fed it to Claude Code anyway. It built a beautiful event-driven system with Redis pub/sub, webhook retries, exponential backoff, dead letter queues, preference management, template engine—3,000 lines of production-ready code.

The client hated it. They wanted email digests sent once daily at 8 AM. That's it.

I wasted 4 hours generating the wrong thing because I didn't clarify the requirement first. The agent executed perfectly on a bad spec.

Now I have a rule: **no agent touches code until I've written a spec that answers "how would I test this?"** If I can't write the acceptance criteria, I don't understand the feature well enough to delegate it.

## The Trade-off Nobody Talks About

You lose the "easy" hours—the ones where you put on music, zone out, and crank through boilerplate. Those hours were mental recovery time between hard problems.

Now my day is 100% hard problems: architecture, client communication, spec writing, reviewing generated code for subtle bugs. It's more mentally exhausting. I need more actual breaks—walks, not context switching.

I also review every line the agents produce. Not because I don't trust them, but because **I'm the one putting my name on the PR.** When a bug hits production at 2 AM, the client emails me, not Claude.

## Getting Started Without the Hype

Don't buy a course. Don't install 15 tools.

1. **Pick one repetitive task** you do on every project. For me: project scaffolding with auth, logging, health checks, Docker, CI.
2. **Write a detailed spec** for that task. Include file structure, naming conventions, library versions, test requirements.
3. **Run it through Claude Code** (or your preferred agent). Compare output to your manual result.
4. **Iterate the spec** until the output matches what you'd write. This takes 3-5 tries.
5. **Save that spec as a template.** Use it on the next project.

That's it. One task automated. Then the next.

The agents aren't magic. They're power tools. You still need to know how to build the house—you're just not swinging the hammer by hand anymore.
