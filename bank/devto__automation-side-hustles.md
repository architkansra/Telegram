# Automation side hustles

# How I Built a $2,300/Month Automation Side Hustle Without Writing Code for Clients

I didn't set out to build an automation business. I was a junior DevOps engineer at a logistics company, tired of watching the sales team manually copy data from emailed PDFs into their CRM every morning. Three hours a day, five days a week, two people doing work a script could handle in minutes.

That was the entry point. Not a business plan—just annoyance at wasted engineering talent.

## The First Paid Gig Came From Internal Frustration

I built a Python script using `pdfplumber` and the HubSpot API. It watched a shared inbox, extracted structured data from attachment PDFs, and created deals with the right properties. Took me two weekends. Saved the sales team 60 hours a month.

The VP of Sales asked if I could do the same for their vendor onboarding process. That conversation became my first $1,200 project.

**What I actually delivered:**
- A scheduled GitHub Action running daily at 6 AM
- Google Sheets as the human-in-the-loop review layer (they didn't trust full automation yet)
- Slack alerts for exceptions
- Documentation a non-technical ops person could follow

The constraint: I couldn't touch their production HubSpot instance directly. Everything had to go through their admin. That added two weeks of back-and-forth.

## Finding the Pattern

After three similar projects, the pattern crystallized. Companies don't want "automation." They want specific, painful manual workflows to stop eating staff hours. The sweet spot:

1. **High volume, low complexity** — Data entry, format conversion, copy-paste between systems
2. **Clear trigger and outcome** — "When email arrives with attachment → create record in System X"
3. **Existing API access** — No screen scraping, no RPA bots clicking buttons
4. **A stakeholder who feels the pain daily** — Not an IT director, the person doing the work

I stopped marketing "automation services" and started pitching specific outcomes: "I'll eliminate the 15 hours your team spends weekly moving Shopify orders into NetSuite."

## The Stack That Actually Works

After trial and error, this combination handles 80% of what small-to-mid businesses need:

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | GitHub Actions / GitLab CI | Free for private repos, version-controlled, familiar to any dev |
| Runtime | Python 3.11+ | `requests`, `pandas`, `pdfplumber`, `openpyxl` cover 90% of data tasks |
| Secrets | GitHub Environments + 1Password CLI | No keys in code, rotation is one command |
| Human review | Google Sheets + Apps Script | Non-technical stakeholders can approve/reject without new tools |
| Alerting | Slack webhooks + PagerDuty (optional) | Visible where the team already lives |
| Monitoring | Healthchecks.io | $16/year for 100 checks, tells you when silence means failure |

**Real constraint:** I don't use Zapier, Make, or n8n for client work. They're great for prototyping, but debugging a failed step in a 12-node visual workflow at 2 AM is miserable. Code I can read, version, and test locally wins every time.

## Pricing That Sustains the Business

I charge three ways depending on the engagement:

**Fixed-scope build** — $2,500–$8,000 for a complete workflow with docs, tests, and 30 days support. Example: "Extract data from 5 vendor PDF formats → validate → create NetSuite vendor bills."

**Monthly retainer** — $600–$1,500/month for ongoing maintenance, new edge cases, and priority fixes. This is where the recurring revenue lives. I have four clients on retainer averaging 18 months each.

**Hourly rescue** — $175/hour for "our Zapier setup broke and nobody knows why." Minimum 4 hours. I take maybe two of these a quarter—they're profitable but don't compound.

**The honest trade-off:** Retainers create dependency. If I get sick or want a month off, I need a backup plan. I've documented runbooks for every client and have a trusted peer who can cover emergencies, but it's not a true "passive" asset. The moment I stop maintaining, the value decays.

## Getting the First Three Clients

No Upwork. No cold email. Three channels that worked:

1. **Former coworkers** — Two of my first four clients were people I'd worked with who moved to operations roles elsewhere. They knew I delivered.
2. **Niche communities** — I answered questions in the NetSuite and HubSpot subreddits and Discords. Not pitching—just solving. "Here's a script that handles that exact error." Two DMs turned into paid work.
3. **Agency overflow** — A local dev shop I'd met at a meetup had clients asking for automation they didn't want to staff. They white-label me at 60% of my rate. Steady work, zero sales effort.

## The Workflow That Keeps It Sustainable

Every project follows this template now. Deviating costs me money.

**Week 1: Discovery (paid, $500)**
- Shadow the manual process for 30 minutes via Zoom
- Document every click, decision point, and exception
- Identify API credentials needed and who owns them
- Deliver: scope doc with fixed price, timeline, and "out of scope" list

**Week 2–3: Build**
- Repo initialized with my cookiecutter template (CI, linting, test structure, secrets pattern)
- Core logic first, wrapped in pure functions—testable without APIs
- Integration layer last, mocked in tests
- Daily commits, even if trivial. Visibility builds trust.

**Week 4: Handoff**
- Run parallel for two weeks: automation produces output, human verifies in Google Sheets
- Zero-difference days = go live
- 30-minute recorded walkthrough for the operator
- Runbook in their Notion/Confluence: credentials, failure modes, how to re-run, how to update selectors

**Ongoing: Retainer rhythm**
- Monthly 15-minute sync (async Loom video usually suffices)
- Quarterly dependency updates and security scan
- New edge cases scoped as micro-projects ($300–$800 each)

## What I'd Do Differently

I waited too long to standardize. The first five projects were bespoke. Client six got the cookiecutter template and I realized I'd saved ~40 hours of setup time. Build the template after project two, not project six.

Also: I undercharged for discovery. That $500 should be $1,500.
