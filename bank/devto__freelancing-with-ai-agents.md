# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work

The pitch for AI in freelancing usually focuses on code generation or content writing. That's the flashy 40%. The other 60%—scope clarification, invoice follow-ups, context switching between five different client codebases, writing the same README structure for the twelfth time—is where I actually save hours.

Here's the system I built after two years of trial and error.

## The Agent Architecture

I run three persistent agents locally via a simple Python orchestrator. Each has a narrow, well-defined job:

**Scope Agent** — Lives in my email and Slack. When a client sends "can you also add X?" it extracts the request, compares it against the signed SOW, and drafts a reply with: what's in scope, what's new, estimated hours, and a change order template. I review and send. Saves ~3 hours/week.

**Context Agent** — Maintains a living `CONTEXT.md` for each client repo. Before I open a codebase I haven't touched in three weeks, I run `python context.py client-name` and get: current branch status, open PRs, last 5 commits summarized, environment quirks (".env.example missing REDIS_URL"), and the testing command that actually works. Built this after losing a morning to a staging environment that required a specific Docker Compose override.

**Admin Agent** — Handles the invoice cycle. Monday 9 AM: pulls tracked time from Toggl, matches to client rates, generates invoices in FreshBooks format, emails me the drafts. Friday 4 PM: checks payment status, sends polite follow-ups for anything past net-15. I still approve every send. But the drafting and tracking? Gone.

## The Orchestrator

```python
# orchestrator.py
import subprocess
import json
from pathlib import Path

AGENTS = {
    "scope": "agents/scope_agent.py",
    "context": "agents/context_agent.py", 
    "admin": "agents/admin_agent.py"
}

def run_agent(name, args):
    result = subprocess.run(
        ["python", AGENTS[name]] + args,
        capture_output=True, text=True, cwd=Path(__file__).parent
    )
    return json.loads(result.stdout) if result.stdout else {}

if __name__ == "__main__":
    import sys
    agent, *args = sys.argv[1:]
    print(json.dumps(run_agent(agent, args)))
```

Each agent outputs JSON. The orchestrator doesn't know what they do—just that they return structured data. This lets me swap implementations without touching the glue.

## Concrete Numbers

| Task | Before | After | Time Saved |
|------|--------|-------|------------|
| Scope change emails | 45 min each | 8 min review | ~3 hrs/week |
| Context ramp-up | 60-90 min | 12 min | ~4 hrs/month |
| Invoice cycle | 90 min/week | 15 min review | ~5 hrs/month |
| **Total** | | | **~18 hrs/month** |

At my rate, that's roughly $4,500/month in reclaimed billable time. The agents cost me ~$200/month in API calls (GPT-4o for scope/context, GPT-3.5-turbo for admin) plus a $5 DigitalOcean droplet.

## The Honest Trade-off

**Hallucinations in scope extraction.**

Two months ago, a client replied "looks good, let's do it" to a change order. The Scope Agent marked it "approved" and moved the tasks to my sprint board. The client had only approved the *concept*—budget approval came from a different stakeholder two weeks later. I had to roll back three tickets and explain the mess.

Now the Scope Agent only marks "client replied positively" and requires my explicit confirmation before moving anything to "approved." I lost the full automation on that step, but I kept the drafting and comparison logic—which is 80% of the value.

## What I Won't Automate

- **Technical decisions.** The Context Agent summarizes; it doesn't suggest architecture.
- **Client relationships.** No agent sends a message without me reading it first.
- **Code review.** I tried. The false positive rate on "this looks wrong but it's actually a deliberate workaround" was too high.

## Getting Started

If you want to build something similar:

1. **Pick one painful, repetitive task** — not "coding," but "writing the same type of email" or "checking the same five things before starting work."
2. **Write the prompt that solves it manually first** — test it in ChatGPT/Claude until output is consistently usable.
3. **Wrap it in a script that takes structured input, returns structured output** — JSON in, JSON out.
4. **Add a human review gate** — never auto-send, auto-commit, or auto-bill.
5. **Measure** — track time before and after for at least two weeks.

The first agent took me three evenings. The second took one. The third took four because I had to reverse-engineer FreshBooks' undocumented API. Start small. The compounding happens when agents share context—my Context Agent now feeds the Scope Agent the current sprint board so it knows what's already committed.

---

*Running this stack on a $5/mo droplet with local LLMs for the simple stuff (Ollama + Llama 3.1 8B for admin drafting) and API calls only for the nuanced scope/context work. Happy to share the prompt templates if anyone wants them in the comments.*
