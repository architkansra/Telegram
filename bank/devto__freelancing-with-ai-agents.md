# Freelancing with AI agents

# How I Run a One-Person Freelance Business With AI Agents

I started treating AI agents like junior contractors about two years into freelancing full-time. Not chatbots I prompt once and copy-paste from — actual multi-step agents that take a task, break it down, execute, and come back with something I can review. The shift in my weekly hours was concrete: I went from billing roughly 25 hours of client work while spending another 15 on admin and research, to billing around 35 hours with admin down to about 4.

Here is the setup that actually stuck.

## What I mean by an agent (not a chatbot)

A chatbot answers one question at a time. An agent loops: it plans, acts, checks its own output, and retries when something fails. In practice, that means I hand it a goal ("produce a competitive analysis of these five SaaS pricing pages") rather than a prompt ("summarize this page"). The agent decides which pages to fetch, extracts the relevant fields, cross-references them, and writes a structured draft. I review. I do not baby-sit each step.

## The three agents I actually run

1. **Research agent.** Built on Claude with MCP servers for web fetch and file system access. Input: a client brief plus a list of questions. Output: a markdown dossier with sources, quotes, and a "what's uncertain" section. This is where I save the most time — roughly 6 hours a week of manual tab-hopping.

2. **Delivery agent.** Runs inside Cursor with the OpenAI Agents SDK orchestrating steps. Input: a spec. Output: a working code scaffold plus a test list. I still write the hard parts (auth, payments, edge cases), but boilerplate and scaffolding are no longer my problem.

3. **Ops agent.** An n8n workflow triggered by a form submission. It drafts the invoice, updates my project tracker, and creates a follow-up reminder. Glue work that used to eat Friday afternoons.

## A concrete workflow: a client deliverable end to end

Take a typical content engagement — a 2,000-word SEO article for a B2B client at $95/hour.

- **Step 1 — Brief intake (5 min).** I paste the client brief into a shared doc with a fixed template: audience, angle, keywords, must-include facts, must-avoid claims.
- **Step 2 — Research agent (15 min, mostly waiting).** It pulls the top-ranking pages for the target keyword, extracts headings and data points, and returns a dossier. I skim it for 5 minutes and flag anything that looks off.
- **Step 3 — Outline (10 min).** I write the outline myself. I never fully delegate structure; this is where my judgment earns the rate.
- **Step 4 — Draft agent (20 min).** Given the outline and dossier, it writes section by section, citing sources inline. Output is a rough draft, not publishable.
- **Step 5 — My edit pass (45 min).** I rewrite the intro, fix tone, cut filler, verify every statistic against the original source.
- **Step 6 — Ops agent (2 min).** Invoice, tracker update, follow-up scheduled.

Total hands-on time: about 75 minutes for a piece that used to take me three hours. Billable stays the same; the freed time goes to a second client or a walk.

## The honest limitation

Agents are confident about things they should not be confident about. My research agent once quoted a fabricated statistic with a plausible-looking source URL. I caught it because I verify every number before it reaches a client — but the failure mode is real, and it is not rare. So I added a hard rule: nothing the agent writes gets sent externally without my read-through, and any claim with a number needs a primary source I personally opened.

There is also a cost floor. Between API spend and the n8n hosting, I pay roughly $60–$90 a month. That is cheap against
