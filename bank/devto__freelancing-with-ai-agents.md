# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I used to think AI would replace freelancers. Then I started treating it like a junior developer who never sleeps, never complains, and occasionally hallucinates a library that doesn't exist.

Six months ago, I was billing 35 hours a week on client work and spending another 15 on proposals, invoicing, context switching, and the mental overhead of remembering which repo uses which linting config. Now I bill 30 hours on actual deliverables and spend maybe 5 on the rest. The other 15 hours went back to my life.

Here's the system that got me there.

## The Mental Model: Agents, Not Assistants

Most freelancers use ChatGPT like a search engine. Ask a question, get an answer, copy-paste, move on. That's not an agent. That's a very confident intern.

An agent has:
- **Persistent context** across sessions
- **Defined boundaries** on what it can touch
- **Feedback loops** so it learns your preferences
- **Accountability** — you review its output before it ships

I run three agents daily. Each has a specific role, a dedicated context window, and a clear "definition of done."

## Agent 1: The Proposal Writer

**Tool stack:** Claude 3.5 Sonnet via API, a Notion database of past proposals, a JSON schema for output.

**Context I feed it:**
- 50+ past proposals (winning and losing)
- My rate card and negotiation boundaries
- Client intake form responses
- A style guide: "No corporate speak. No 'leverage.' No 'synergy.' Write like a human who knows their craft."

**The workflow:**
1. Client fills my Typeform intake (budget, timeline, stack, pain points)
2. Webhook triggers the agent with the form data + relevant past proposals
3. Agent drafts three options: conservative, standard, aggressive scope
4. I review, tweak the pricing section, send

**Results:** Proposal time dropped from 90 minutes to 12. Close rate held steady at ~35%. The agent writes better discovery questions than I do because it's seen every client answer pattern across two years.

**The catch:** It once invented a "React Native Web" migration approach that doesn't exist. I caught it because I knew the stack. If I hadn't, the client would have signed for impossible work. **Always review technical claims.**

## Agent 2: The Code Reviewer

**Tool stack:** GitHub Actions + GPT-4o-mini (cheap, fast, good enough for pattern matching), custom ruleset.

**Context:**
- My team's style guide (ESLint config, naming conventions, PR template)
- 200+ past PRs with my comments
- Architecture decision records for the current project

**The workflow:**
1. PR opens → agent runs first
2. It comments on: missing tests, inconsistent naming, security anti-patterns, bundle size regressions
3. It *doesn't* comment on: architectural decisions, trade-offs, "I would have done it differently"
4. I review its comments + add my own → approve

**Numbers:** Catches ~60% of the nitpick comments I used to make. Saves me 20-30 minutes per PR. On a project with 3-4 PRs/day, that's 2 hours back.

**The catch:** It misses context-dependent issues. It flagged a "magic number" that was actually a hardware register address documented three files away. It doesn't read the whole repo — just the diff and linked files. **You still need to read the code.**

## Agent 3: The Admin Handler

**Tool stack:** n8n (self-hosted), Gmail API, Notion API, Stripe webhook, Calendly webhook.

**What it actually does:**
- Invoices generated and sent on net-15 trigger
- Late payment reminders at day 16, 30, 45 (escalating tone)
- Calendar conflicts resolved: "Client X booked 2pm Thursday but you have deep work block — propose 11am or 4pm?"
- Expense categorization from forwarded receipts
- Weekly digest: "You billed 28 hours. 3 invoices unpaid ($12,400). 2 proposals pending. 1 contract renewal due."

**Time saved:** ~5 hours/week. The mental load reduction is harder to quantify but real — I stopped waking up at 3am wondering if I sent that invoice.

**The catch:** It once sent a late notice to a client who'd paid via wire transfer that hadn't cleared Stripe yet. Awkward email to smooth over. **Financial triggers need a human verification step for non-instant payment methods.**

## The Integration Layer: Making Them Talk

The agents don't operate in isolation. They share a Notion workspace as a memory layer:

```
Proposal Agent → writes project spec → Notion
Code Review Agent → reads spec from Notion → enforces conventions
Admin Agent → reads project status from Notion → triggers invoices
```

When a proposal becomes a signed contract, I change one Notion status field. The admin agent picks it up, creates the Stripe subscription, sends the welcome packet, schedules the kickoff call. Zero manual steps.

## What This Costs

| Component | Monthly Cost |
|-----------|-------------|
| Claude API (proposals) | ~$45 |
| GPT-4o-mini (code review) | ~$12 |
| n8n self-hosted (VPS) | $6 |
| GitHub Actions minutes | Free tier |
| **Total** | **~$63/month** |

At my rate, that's 45 minutes of billable time. It pays for itself in the first proposal.

## The Honest Limitation

**Agents amplify your existing process. They don't fix a broken one.**

If your proposals are vague, the agent writes vague proposals faster. If your code review standards are "looks good to me," the agent learns to approve everything. If you don't know what "done" looks like for admin tasks, the agent will confidently do the wrong thing on a schedule.

I spent three months refining my *manual* process before I automated a single step. The agents codified discipline I already had. They didn't create it.

## Getting Started This Week

1. **Pick one repetitive task** you do weekly that has clear inputs/outputs
2. **Document your process** as if explaining to a junior — every decision point, every "it depends"
3. **Build a test set** of 10-20 real examples with your desired outputs
4. **Prompt engineer against the test set** until it passes 90%+
5. **Run in shadow mode** for two weeks — agent works, you review everything, compare
6. **Graduate to production** only when you trust it more than yourself tired

Start with proposals or invoicing. High leverage, low risk, clear success criteria.

---

The freelancers who thrive aren't the
