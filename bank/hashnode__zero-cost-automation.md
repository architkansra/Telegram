# Zero-cost automation

# Zero-Cost Automation: The Exact Stack I Run for $0 a Month

I run a six-step content pipeline across four channels for $0 a month. The stack is not a secret, none of it depends on a launch promo, and the only place a credit card is required is one provider I'll flag inline. Here is the exact setup, the limits I actually hit, and the one trade-off that makes me consider paying.

## The stack and its real limits

Each tool below has a free tier I use as the primary runtime, not as a trial.

- **n8n (self-hosted, community edition)** on an Oracle Cloud Always Free instance: 2 OCPU, 12 GB RAM, ARM. No license cost. This is the orchestrator.
- **Google Apps Script** on a standard free Google account: 90 minutes of total execution time per day, 6 minutes per single invocation. I use it for Google Workspace glue (Sheets, Gmail, Drive).
- **Make** free plan: 1,000 operations per month. I reserve it only for the two integrations n8n lacks natively in my flow.
