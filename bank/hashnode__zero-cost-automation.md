# Zero-cost automation

# How to Build a Zero-Cost Automation Engine Using GitHub Actions and Cloudflare

When building backend automations, recurring software-as-a-service fees quietly kill margins. Paying $20 to $50 each month for workflow platforms makes sense when an enterprise foots the bill, but it is unnecessary overhead for independent developers and automated micro-projects.

You can construct a resilient, fully automated data pipeline that costs exactly zero dollars per month. The entire architecture relies on the permanent free tiers of GitHub Actions, Cloudflare Workers, and SQLite or raw Git-backed storage. 

Here is the exact blueprint I use to run recurring tasks, process data, and trigger external webhooks without a credit card on file.

---

## The Architecture

The system splits responsibilities across two decoupled layers:

1. **The Scheduler and Heavy Compute Engine:** GitHub Actions.
2. **The Ingestion and Webhook Router:** Cloudflare Workers.

GitHub provides 2,000 free runner minutes per month for private repositories (and effectively unlimited minutes for public repositories). If a Python or Node.js processing script runs for 40 seconds every 4 hours, that equates to 6 runs per day, or 180 runs per month. Total compute consumption sits around 120 minutes per month—roughly 6 percent of the private repo quota.

Cloudflare Workers provides 100,000 free requests per day with a 10-millisecond CPU execution ceiling per request, which is more than enough headroom for receiving inbound webhooks, sanitizing payloads, and dispatching events.

```
External Webhook / User
         │
         ▼
[Cloudflare Worker]  ──(Filters / Validates)
         │
         ▼ (Dispatches Repository Dispatch Event)
[GitHub Actions Runner]
         │
         ├─ Pulls dependencies
         ├─ Executes logic (Python / Node)
         ├─ Writes state (Git / External API)
         └─ Exits cleanly (0 billed seconds idle)
```

---

## Step 1: Handling Inbound Triggers via Edge Workers

When an automation needs to react to an inbound event (like a payment alert, a form submission, or a third-party webhook), you should not keep a virtual private server idling. 

Deploy a Cloudflare Worker that accepts an HTTP POST request and dispatches a `repository_dispatch` event directly into your private GitHub repository.

```javascript
export default {
  async fetch(request, env) {
    if (request.method !== "POST") {
