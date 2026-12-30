# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work

The pitch for AI agents usually sounds like magic: "Automate your entire business while you sleep." The reality is messier and more useful.

I've spent the last two years integrating agents into my freelance development practice. Not the flashy "autonomous CEO" demos you see on Twitter. The actual, unglamorous work: research, specification writing, test generation, documentation, client communication drafts, invoice follow-ups.

Here's what actually works, what doesn't, and the specific setup I use.

## The Mental Model Shift

Stop thinking of agents as junior developers. Think of them as **infinite interns who never sleep but have zero context**.

An intern you hire once and they learn your codebase, your clients, your preferences. An agent starts fresh every session unless you build the context infrastructure. That infrastructure is the real work.

## My Agent Stack (Specific Tools, Real Costs)

**Primary: Claude Code (Anthropic's CLI agent)**
- $20/month for Pro, ~$5-15/month in API usage for heavy weeks
- Best at: reading large codebases, writing tests, refactoring with context
- Weakness: no persistent memory between sessions

**Secondary: Cursor with custom agents**
- $20/month
- Best at: inline editing, quick refactors, "write me a test for this function"
- I've built 12 custom agents for repetitive patterns

**Orchestration: Custom Python scripts + cron**
- Runs nightly: checks GitHub issues, drafts PR descriptions, updates changelog, pings stale PRs
- Cost: ~$3/month in API calls

**Communication: GPT-4o via API for email drafts**
- Feeds client emails + project context → outputs reply drafts
- I review every single one. Never auto-send.
- Cost: ~$2/month

Total: ~$45-55/month. Pays for itself if it saves me 2 hours.

## Workflow 1: Specification Writing (Saves 3-4 Hours/Project)

Clients send vague requests: "Make the dashboard faster" or "Add user roles."

Old way: 2-3 hours of back-and-forth, then writing a spec myself.

New way:
```
1. Dump client email + relevant codebase files into Claude Code
2. Prompt: "Write a technical spec for this feature. Include: data model changes, API endpoints, 
   migration strategy, edge cases, and test scenarios. Ask me 3 clarifying questions before finalizing."
3. Review the 3 questions, answer them
4. Agent produces complete spec with checkboxes
5. Send to client for approval
```

The spec quality is 85% of what I'd write. The remaining 15% is institutional knowledge the agent can't have: "Client's legacy auth system chokes on nullable foreign keys" or "Their DevOps guy rejects any migration that requires downtime."

I add those manually. Total time: 45 minutes instead of 3 hours.

## Workflow 2: Test Generation (Saves 5-8 Hours/Project)

I hate writing tests. I know they matter. Agents don't hate anything.

```
1. Point agent at a module: "Generate comprehensive pytest suite. Cover happy paths, 
   edge cases, error conditions. Use our existing fixtures in tests/conftest.py. 
   Follow the arrange-act-assert pattern in tests/utils/test_helpers.py"
2. Agent writes 80-150 tests in 2-3 minutes
3. I run them, fix the 10-15% that hallucinate wrong assertions
4. Commit
```

Real numbers from last project: 147 tests generated, 18 needed fixes, 4 caught actual bugs in my implementation. Net time: 1.5 hours vs 6-8 hours manual.

**Critical detail**: You must feed the agent your *existing* test patterns. Otherwise it writes generic pytest that doesn't match your conventions and you spend more time fixing style than writing from scratch.

## Workflow 3: Client Communication (Saves 2-3 Hours/Week)

I built a simple pipeline:

```
Incoming email → Extract: client name, project, urgency, technical details
                → Pull: last 5 emails, current sprint status, open issues
                → Generate: 3 response options (formal, casual, technical)
                → Present to me in a simple CLI menu
                → I pick one, edit, send
```

Example from last month:
> Client: "The export feature is broken again"
> 
> Agent draft option 1: "I've identified the root cause — the CSV parser fails on UTF-8 characters in the new supplier names. Fix deployed, will monitor."
> 
> Agent draft option 2: "Thanks for flagging. Looking into it now — appears to be an encoding issue with the new data. Will have an update within 2 hours."
> 
> Agent draft option 3: "Fixed. The issue was special characters in supplier names breaking the CSV export. Deployed a patch and added validation to prevent regression."

I picked option 2, added "Root cause: UTF-8 BOM in supplier CSV upload. Patch includes validation + test case." Sent.

The agent doesn't know the fix. It knows *how to communicate* while I'm debugging. That separation matters.

## Workflow 4: Invoice Follow-ups (Saves Awkward Conversations)

```
Cron runs every Monday 9 AM:
1. Query FreshBooks API for invoices > 14 days overdue
2. For each: generate polite escalation email with context
   - Invoice number, amount, days overdue
   - Previous communication history
   - Project status (active/paused/done)
3. Save as drafts in Gmail, label "Review: Invoice Follow-up"
4. I review Tuesday morning, send or adjust
```

Zero awkward "hey just checking on this" emails written by me in 18 months. The agent handles the emotional labor of escalation language. I handle the relationship decisions.

## The Limitation No One Talks About

**Context rot.**

Agents don't remember. Every session starts blank. My custom agents have system prompts with my preferences, but they don't know:
- That client X's staging environment caches aggressively
- That the `UserService` refactor from March broke `NotificationService` in a way the tests don't catch
- That the PM prefers Jira tickets over GitHub issues for billing-tracked work

I've tried every "memory" solution: vector databases, knowledge graphs, Notion sync, custom RAG. They all fail the same way — **retrieval precision drops below usefulness after ~2 weeks**.

My compromise: **Living context documents.**

```
/context
  ├── client-acme.md          # Updated
