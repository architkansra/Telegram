# Freelancing with AI agents

# Freelancing With AI Agents: A Practical System That Keeps Me Accountable

I run a small freelance practice building automations, site fixes, and data cleanup. AI agents changed my output, but not in the “press a button and get money” way. The useful version is narrower: an agent is a fast junior operator that can read files, call tools, draft changes, and stop for review. My job is to define the task, constrain the environment, verify the result, and own the client conversation.

## What I Actually Sell

I do not sell “AI.” I sell finished outcomes with a clear acceptance criteria list. Three offers pay consistently:

1. **Website audit and repair package** — $900 to $1,800  
   Scope: crawl a 15 to 40 page site, identify broken links, slow pages, form failures, accessibility issues, and produce a prioritized fix list. If the client wants fixes, I quote separately.

2. **Data cleanup and migration** — $500 to $2,500  
   Scope: normalize CSV or spreadsheet exports, remove duplicates, standardize phone numbers and dates, flag suspicious rows, and load into the client’s CRM or database.

3. **Content repurposing** — $300 to $900 per batch  
   Scope: turn one long article or webinar transcript into 8 to 12 short posts, email snippets, and a FAQ page, all in the client’s voice.

The agent helps with volume. The client pays for judgment.

## My Operating Rule

The agent never touches production directly. It works in a sandbox, returns a diff or draft, and waits for approval. This one rule prevents most expensive mistakes.

My standard stack:

- A coding agent for repository work
- Playwright for browser checks and screenshots
- GitHub for version control and pull requests
- A test runner for automated checks
- A spreadsheet tool for data inspection
- A notes file for client-specific style and constraints

I keep a `PROJECT_RULES.md` file in every repo or project folder. It includes:

- Allowed commands
- Files the agent may edit
- Files it must not touch
- Required tests before completion
- Client tone examples
- Naming conventions
- Known pitfalls

A vague prompt like “fix the site” creates vague work. A task file with exact scope creates reviewable work.

## Workflow for a Website Audit

Here is the process I use for a typical site audit.

### 1. Intake and scope lock

I ask the client for:

- Primary domain
- Three most important user journeys
- Login test account if needed
- Any pages excluded from review
- Preferred report format

I write the acceptance criteria before touching the site. Example:

- Every internal link returns a 2xx or intentional redirect
- Contact form submits successfully in desktop and mobile views
- Largest Contentful Paint under 2.5 seconds on the top five landing pages
- No console errors on the three main user journeys
- Report includes screenshot evidence for every issue

### 2. Agent pass

I give the agent a task like:

> Crawl the listed URLs. Check status codes, redirect chains, page weight, console errors, and form behavior. Save screenshots for failures. Do not change any files. Produce `audit.md` with issue, evidence, severity, and recommended fix.

The agent can inspect and document. It cannot deploy.

### 3. Human review

I review the full output, not just
