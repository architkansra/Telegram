# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work

I used to spend four hours on a Tuesday formatting a client's Notion workspace. Not building it—formatting. Headers, icons, database views, template buttons. The kind of work that pays the same whether I do it or a junior does it, but clients expect *me* to do it because "you know the system best."

That changed when I stopped treating AI like a chatbot and started treating it like a delegable team member.

## The Setup That Actually Works

I run three persistent agents through a local orchestration layer (I use LangGraph, but n8n or even a well-structured Make scenario works). Each agent has a defined role, context window, and escalation path.

**Agent 1: Specification Parser**  
Input: Raw client briefs, Loom transcripts, messy Notion pages.  
Output: Structured PRDs with acceptance criteria, edge cases flagged, questions for clarification.  
Tools: Whisper for audio, GPT-4o for extraction, a custom JSON schema I refined over 40 projects.

**Agent 2: Scaffold Generator**  
Input: The PRD from Agent 1.  
Output: Repository structure, boilerplate, config files, CI/CD pipeline, README with setup instructions.  
Stack-specific: I maintain prompt templates for Next.js/TypeScript/Tailwind, Rails/Postgres, and Python/FastAPI. Each template encodes my opinions—ESLint rules, folder structure, test conventions.

**Agent 3: Review & Polish**  
Input: My PR diffs before I push to client review.  
Output: Inline comments on naming, missing error handling, performance flags, accessibility gaps.  
It catches the `console.log` I forgot, the missing `alt` text, the N+1 query I introduced while refactoring.

## The Numbers

| Task | Before Agents | After Agents | Time Saved |
|------|---------------|--------------|------------|
| Project scaffold (Next.js + auth + DB) | 3.5 hrs | 22 min | 3 hrs 8 min |
| PRD from 45-min client call | 2 hrs | 18 min | 1 hr 42 min |
| Code review pass (500-line PR) | 35 min | 6 min | 29 min |
| Notion workspace setup | 4 hrs | 45 min | 3 hrs 15 min |

These aren't theoretical. They're from my last twelve client engagements, tracked in Toggl.

## Where the Human Stays Essential

The agents don't talk to clients. They don't negotiate scope. They don't decide when to push back on a bad architectural request because the client's CTO "read a blog post." They don't explain *why* we're not using Kubernetes for a three-person MVP.

I still write the complex business logic. The agents scaffold the authentication module; I write the permission matrix that maps to the client's actual org chart. They generate the test file structure; I write the integration tests that catch the race condition in the payment webhook handler.

## The Honest Trade-off

**Context rot is real.**

Agents drift. The specification parser starts hallucinating acceptance criteria after ~15 projects without prompt maintenance. The scaffold generator accumulates deprecated patterns (I caught it generating `getServerSideProps` in a pure App Router codebase last month). The reviewer develops blind spots—it stops flagging missing `loading.tsx` files because it "learned" I usually add them manually.

I spend roughly two hours per month per agent rewriting prompts, updating few-shot examples, and pruning the context window. That's six hours monthly overhead. If I bill $150/hr, that's $900/month in maintenance. It pays for itself by project three, but it's not zero.

## How to Start Without Overbuilding

Don't build an orchestration framework. Start with one repetitive deliverable you hate.

For me, it was the project kickoff packet: PRD + repo + Notion workspace + Linear project + GitHub labels + README. I recorded myself doing it three times, transcribed the steps, and built a single linear prompt chain in a `.md` file I copy-paste into ChatGPT.

```
1. Paste client brief → get structured PRD
2. Paste PRD + stack choice → get repo scaffold commands
3. Paste PRD → get Notion workspace JSON import
4. Paste PRD → get Linear project template (epics, issues, labels)
```

Four prompts. One copy-paste session. Fifteen minutes instead of four hours.

Once that saves you consistent time, *then* wrap it in code. Add version control to your prompts. Build the orchestrator. But prove the value first.

## What I'd Tell My Past Self

The first agent you build should replace your most annoying recurring deliverable—not your most impressive one. Impressive work is why clients hire you. Annoying recurring work is why you burn out.

And keep a "human only" list. Mine has five items: client calls, architectural decisions, scope negotiations, hiring subcontractors, and firing clients. Everything else is negotiable.

---

*Currently running this stack across 3 retainer clients and 2 project-based engagements. Happy to share the prompt templates if anyone wants them—drop a comment and I'll put together a gist.*
