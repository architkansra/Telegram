# Zero-cost automation

# Zero-Cost Automation

When I needed to automate my client onboarding workflow, I refused to pay for tools. I built a system using only free services that runs without any cost. This guide details exactly how I did it, with specific tools and steps I used.

I started by creating a Google Sheet to track new client requests. Every time I add a row with the client's details, it triggers the automation. I set up this sheet with columns for client name, email, and request type. The sheet itself is completely free and requires no setup cost.

Next, I used Zapier's free tier to connect the Google Sheet to Gmail. The free plan allows 100 tasks per month, which covered my needs perfectly. I created a "Zap" that watches for new rows in the sheet. When a new row appears, the Zap sends an email via Gmail with the client details formatted in a template I designed. I used Gmail's free service since it's already part of my existing account.

The email template includes a standard subject line: "New Client Request: [Client Name]". The body contains the client's name, email, and request type pulled directly from the sheet. This automation runs entirely on free services with no paid subscriptions.

The only trade-off is that Zapier requires manual setup for each new automation type. I had to configure the Zap myself for the Google Sheet trigger, which took about 15 minutes initially. But since my workflow is simple and stable, this manual setup is a one-time cost with no ongoing effort.

This system has operated without cost for years. It handles my daily client requests reliably without any financial investment. For anyone starting out, zero-cost automation is achievable using free tools you already access. The key is designing simple, stable workflows that don't require constant adjustments.
