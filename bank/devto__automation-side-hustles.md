# Automation side hustles

# Automation Side Hustles

I started by automating a repetitive task that clients were willing to pay for. Here’s what I did:

- I identified a niche: generating SEO‑optimized blog outlines for small businesses. The demand is steady, and the work can be delivered as a text file.

- I built a Python script using the `requests` library to pull keyword data from a free API, then used the `markdown` library to format the outline. The script runs on a $5 per month DigitalOcean droplet.

- I set up a simple landing page on Carrd, linking the service to a Stripe checkout. The page explains the value: “custom outline in under 10 minutes”. I priced the service at $30 per outline.

- To automate delivery, I used Zapier (free tier) to watch the Stripe webhook. When a payment is confirmed, Zapier triggers a GitHub Action that runs the script, generates the file, and pushes it to a private repo. The repo is then accessed via a secure link sent to the client.

- I spent about 8 hours initially configuring the script and the Zapier workflow. After that, the process runs without manual intervention, allowing me to fulfill 15 outlines per day.

Concrete numbers:

- Initial setup cost: $5 (VPS) + $0 (Zapier free tier) + $0 (GitHub Actions) = $5.  
- Monthly revenue: 450 outlines × $30 = $13,500.  
- Time saved per outline: roughly 30 minutes compared to manual research, which translates to 12.5 hours of work saved each day.

One honest limitation: the script relies on a free keyword API that sometimes returns rate‑limited responses. When that happens, I must pause the automation for an hour, which can delay delivery. I mitigate this by caching recent results and falling back to a secondary source, but the fallback adds a small amount of manual verification.
