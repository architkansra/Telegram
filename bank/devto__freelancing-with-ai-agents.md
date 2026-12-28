# Freelancing with AI agents

# I Built a Portfolio of AI Agents That Work While I Sleep — Here's the Exact Architecture

I run six AI agents that handle 40% of my freelance workload. Not chatbots I talk to — autonomous agents that execute tasks, produce deliverables, and report back without me opening a laptop. This is how the system works, what it costs, and where it falls apart.

## The Problem I Was Solving

My freelance practice had a ceiling. Twelve billable hours a day, maybe eight of them productive. The rest vanished into email triage, scope documentation, file organization, code boilerplate, and the administrative tax that nobody prices into their hourly rate.

I tried templates. I tried snippets. I tried automation scripts. None of it held because the work was different every time. An agent that reformats a proposal doesn't help when a client sends a 40-page requirements doc and you need a scoped estimate in twenty minutes.

So I built agents that could handle variance — tasks with fuzzy inputs, multiple steps, and judgment calls baked in.

## The Stack

Here's what I run, layer by layer:

**Orchestration layer:** A custom Python dispatcher I wrote in about 60 hours total. It queues tasks, assigns them to the right agent, collects outputs, and logs everything to a local SQLite database. I chose Python over existing frameworks because I wanted full control over retry logic and cost tracking.

**Agent layer:** Six specialized agents, each backed by a different model or model configuration:

1. **Scout** — Research agent. Takes a client brief, pulls apart requirements, identifies ambiguities, outputs a structured question list I can send to the client before scoping.
2. **Architect** — Technical planning agent. Given a scoped project, produces a file structure, dependency list, and task breakdown with time estimates.
3. **Builder** — Code generation agent. Takes the Architect's output and produces implementation code in batches, with inline tests.
4. **Editor** — Review agent. Reads Builder output against the Architect's spec and flags mismatches, style violations, and logic errors.
5. **Writer** — Content agent. Handles documentation, client-facing summaries, changelogs, and proposal drafts.
6. **Clerk** — Administrative agent. Manages file naming conventions, generates invoices from project logs, updates my project tracker.

**Model layer:** Mixed. Scout and Writer use Claude via API for its handling of long context. Builder uses a local Llama variant for cost reasons — it handles code generation fine and I'm not paying per token. Architect and Editor use GPT-4-class models for reasoning quality. Clerk runs on a cheap model because its tasks are structured.

**Memory layer:** Each agent has a persistent context file — a markdown document that accumulates project-specific knowledge. When I start work with a client, Scout generates an initial context file. Other agents read it. I edit it manually when something important comes up that the agents miss.

## What Each Agent Actually Does

### Scout

Input: A raw client email or brief, pasted as text.

Process: Parses for explicit requirements, implicit assumptions, and missing information. Generates three sections:

- What the client clearly wants
- What the client assumes but hasn't stated
- What's ambiguous and needs clarification

Output: A numbered question list I copy into my reply to the client. Last month, this saved me roughly 45 minutes per project on scoping alone. The agent also flags red flags — scope creep language, unrealistic timelines, tech choices that conflict with stated constraints.

### Architect

Input: A confirmed project scope (my notes plus client answers).

Process: Decomposes the project into milestones. For each milestone, identifies dependencies, estimated hours, and technical risks. Produces a file tree and a flat task list with ordering constraints.

Output: A markdown project plan I paste into my task manager. I review every line — the agent estimates are optimistic by about 20%, which I adjust manually. But the structure it produces is consistent, and I never forget a dependency anymore.

### Builder

Input: A single task from the Architect's breakdown, plus relevant context files.

Process: Generates implementation code. I've constrained it to produce code in units under 200 lines, with a test file alongside every implementation file. If a unit exceeds the limit, it splits.

Output: Code files on my local filesystem, organized per the Architect's file tree. I review each batch before moving to the next. This is the agent that needs the most babysitting — roughly 30% of outputs need revision.

### Editor

Input: Builder's output plus the Architect's spec for that task.

Process: Compares implementation against spec. Checks for: missing functionality, style inconsistencies, untested edge cases, security issues in web-facing code, and naming convention violations.

Output: A review document with pass/fail per requirement and specific line references for problems. I act on the review before sending code to clients.

### Writer

Input: Varies — project plans, code diffs, client communication drafts.

Process: Produces client-facing documents. Proposals, status updates, technical documentation, changelogs. I give it tone instructions per client (some want formal, some want casual, one wants bullet points only).

Output: Draft text I edit before sending. The agent gets me from blank page to 80% draft in under two minutes. My editing pass takes 5-10 minutes. That's the difference between dreading documentation and actually doing it.

### Clerk

Input: Project events (milestone completed, project started, invoice due).

Process: Updates my project tracker (a local Notion database), generates invoice line items, renames files to my convention, and logs time estimates vs. actuals.

Output: Updated databases and generated documents. This agent runs almost entirely unattended. It's the highest-ROI agent in the system because it eliminates the admin work I used to lose 90 minutes a day to.

## The Dispatcher: How Tasks Flow

The Python dispatcher is simple by design. Here's the core loop:

```python
import sqlite3
import json
from pathlib import Path

class Dispatcher:
    def __init__(self):
        self.db = sqlite3.connect("tasks.db")
        self.agents = {
            "scout": self._run_scout,
            "architect": self._run_architect,
            "builder": self._run_builder,
            "editor": self._run_editor,
            "writer": self._run_writer,
            "clerk": self._run_clerk,
        }

    def queue_task(self, agent_name, input_data, project_id):
        self.db.execute(
            "INSERT INTO tasks (agent, input, project_id, status) VALUES (?, ?, ?, 'queued')",
            (agent_name, json.dumps(input_data), project_id)
        )
        self.db.commit()

    def process_queue(self):
        rows = self.db.execute(
            "SELECT id, agent, input, project_id FROM tasks WHERE status='queued' ORDER BY id"
        ).fetchall()
        
        for task_id, agent_name, input_json, project_id in rows:
            try:
                result = self.agents[agent_name](json.loads(input_json), project_id)
                self.db.execute(
                    "UPDATE tasks SET status='done', output=? WHERE id=?",
                    (json.dumps(result), task_id)
                )
            except Exception as e:
                self
