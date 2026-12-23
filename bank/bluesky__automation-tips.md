# Automation tips

# The Automation Rules I Actually Follow

After building dozens of workflows that run without me, here's what stuck.

## 1. Start with the manual version
I never automate something I haven't done by hand at least five times. The first three runs reveal edge cases. Runs four and five reveal the actual pattern. If I skip this, I automate the wrong thing.

## 2. One tool per job category
- **n8n** for multi-step logic with branching (my current count: 47 workflows)
- **Zapier** only for simple A→B connections where I need zero maintenance
- **GitHub Actions** for anything touching code repos
- **cron + shell scripts** for server-side cleanup tasks

Mixing these creates debugging nightmares. I learned this after spending six hours tracing a failure across three platforms.

## 3. Build observability first
Every workflow gets a Slack webhook on failure and a daily summary of runs. Cost: ~$3/month in webhook calls. Saved me from silent failures twice last quarter.

## 4. Version control the logic
n8n workflows export as JSON. I commit those to a private repo with commit messages like "fixed retry logic for Stripe webhook timeout." Future me understands why.

## 5. The hard limit
I don't automate decisions that require context I can't codify. Client onboarding emails? Yes. Pricing negotiation responses? Never. The boundary moves as I get better at encoding context, but it exists.

**Trade-off:** This approach is slower to start. My first workflow took three evenings instead of one hour. But the ones I built this way have run for 18+ months without touches. The quick ones broke within weeks.
