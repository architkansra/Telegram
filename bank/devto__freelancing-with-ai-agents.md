# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Three years ago I turned down a $12,000 project because I was already at capacity with three other clients. Last month I delivered that same scope of work for a different client while only spending 15 hours on it myself. The difference wasn't working faster—it was delegating the right pieces to AI agents that run in the background while I focus on the parts clients actually pay premium rates for.

## What I Mean by "AI Agents" in This Context

Not chatbots. Not one-off prompts. I'm talking about persistent workflows that take a defined input, execute multiple steps, and return a usable deliverable without me babysitting them.

My stack: n8n for orchestration, GPT-4o and Claude 3.5 Sonnet for reasoning, Firecrawl for web research, and a few custom Python scripts for data transformation. All running on a $40/month VPS. Total setup time was about two weekends.

## The Three Workflows That Actually Save Me Time

### 1. Competitive Research Briefs (Saves 3-4 hours per project)

Clients used to pay me $500-800 for "market landscape" decks. Now I feed the agent a company URL and target keywords. It:

1. Crawls the top 20 organic results for those keywords
2. Extracts pricing, positioning, feature claims, and social proof from each competitor site
3. Clusters findings into a structured JSON: pricing tiers, differentiation angles, gaps
4. Outputs a Notion page with screenshots, quotes, and a one-paragraph strategic summary

I review the output in 15 minutes, add my judgment calls, and send it over. Client perceives the same value. I keep the margin.

**The catch:** It hallucinates pricing about 15% of the time when competitors hide prices behind "contact sales" forms. I have to manually verify any specific dollar amounts before they reach the client.

### 2. First-Draft Technical Specifications (Saves 6-8 hours per project)

When a client sends a vague brief like "we need a dashboard for our sales team," the agent:

1. Asks me 5-7 clarifying questions via a simple form (I built this in Typeform, webhook to n8n)
2. Generates a PRD with: user stories, data models, API endpoints, state management decisions, edge cases
3. Includes a "risks and assumptions" section that flags what's missing

I spend 45 minutes editing, then send it to the client for approval. They think I'm unusually thorough. I'm just not starting from zero.

**The catch:** The agent defaults to React/TypeScript/Postgres even when the client's stack is Vue/Python/Mongo. I have to inject stack context in the initial prompt or it produces useless code architecture.

### 3. QA Test Case Generation (Saves 2-3 hours per sprint)

Before every release, I paste the updated user stories into a Slack channel. A bot picks them up and:

1. Generates happy path, edge case, and negative test cases for each story
2. Formats them as CSV for import into TestRail
3. Tags each case with priority and estimated execution time

My QA contractor imports and runs them. I review failures only.

**The catch:** It generates about 30% redundant cases when stories overlap. I built a deduplication step using embeddings, but it's not perfect. Still faster than writing from scratch.

## The Economics Breakdown

| Workflow | My Old Time | Agent Time | My Review Time | Monthly Savings |
|----------|-------------|------------|----------------|-----------------|
| Competitive Research | 3.5 hrs | 8 min | 15 min | ~14 hrs |
| Technical Specs | 7 hrs | 3 min | 45 min | ~26 hrs |
| QA Test Cases | 2.5 hrs | 2 min | 20 min | ~9 hrs |
| **Total** | **13 hrs** | **13 min** | **80 min** | **~49 hrs** |

At my billable rate, that's roughly $7,350/month in reclaimed capacity. The VPS and API costs run about $180/month. Net gain: $7,170.

## What I Still Do Myself (And Why)

- **Client discovery calls** — Agents can't read hesitation in a prospect's voice or navigate political dynamics in a buying committee
- **Architecture decisions with trade-offs** — The agent suggests patterns; I choose based on team skill gaps, technical debt, and business timeline
- **Code review on security-sensitive paths** — I've caught auth bypasses the agent missed because it doesn't understand the threat model
- **Pricing conversations** — An agent once quoted a client 40% below my floor because it optimized for "win rate" instead of "margin." Never again.

## The Limitation No One Talks About

Agents make me *look* more productive, but they also make me *feel* less connected to the craft. When 40% of your output is supervised delegation, you stop developing the muscle memory that makes you sharp on the 60% you still own. I've noticed my own debugging intuition dulling on projects where I leaned too hard on the spec generator. Now I force myself to build one small feature from scratch every sprint—no agent assistance—just to stay honest.

## How to Start Without Overbuilding

1. Pick **one** repetitive deliverable you produce monthly
2. Document the exact steps you take (screenshots, keystrokes, decision points)
3. Build the minimal n8n workflow that replicates *only* the mechanical steps
4. Keep the judgment steps human
5. Measure: did it actually save time after review overhead?

My first workflow took 6 hours to build and saved 40 minutes the first month. Not worth it. The third workflow took 3 hours and saved 6 hours monthly. That's the inflection point.

---

*Running these agents on a Hetzner CX42. Happy to share the n8n JSON exports if anyone wants a starting point—DM me on LinkedIn.*
