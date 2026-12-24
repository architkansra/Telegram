# Zero-cost automation

# Zero-Cost Automation: The Stack I Use Before Paying for Software

I treat automation as a cost-control tool, not a hobby. Before I pay for a SaaS workflow, I try to build the same result with tools I already have access to at no new monthly cost. The goal is simple: remove repetitive manual steps without adding a bill.

Zero-cost does not mean zero effort. It usually means trading money for setup time, monitoring time, and occasional repairs. That trade is worth it only when the workflow is stable and the manual version is genuinely annoying.

## My decision filter

I automate a task only when all four conditions are true:

1. The input is predictable.
2. The output is easy to verify.
3. A failure is annoying, not catastrophic.
4. The manual task repeats often enough to justify setup.

A good candidate is "save each invoice PDF to a client folder and add one row to a tracking sheet." A bad candidate is "automatically email every customer about account changes," because the blast radius is too large and the tone may need human judgment.

I keep a short backlog in a notes file with four columns:

- Task name
- Trigger
- Manual minutes per run
- Risk if wrong

If a task scores high on minutes and low on risk, it moves to the build queue.

## The free stack I actually use

I prefer boring tools over impressive demos.

**Google Apps Script** is my first choice when the data already lives in Google Workspace. It can read emails, create Drive folders, append rows to Sheets, and send notifications. It is not glamorous, but it removes a lot of glue work.

**n8n**, self-hosted, is my fallback when I need visual branching, webhooks, or integrations outside Google. It is open source, and I run it on infrastructure I already pay for or on
