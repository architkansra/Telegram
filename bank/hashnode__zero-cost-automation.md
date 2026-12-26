# Zero-cost automation

# Zero-Cost Automation

I’ve automated my weekly report generation using Google Apps Script, a free tool built into Google Workspace. Every Sunday at 2 AM, a script runs in my Google account to compile sales data from three different Sheets into one summary. The script checks for new entries in Sheet1 (tracking daily sales), then pulls totals from Sheet2 (product costs) and Sheet3 (client projects) before formatting the output in Sheet4. It takes 15 minutes to set up: I created a new script project, pasted this code, and set a time-driven trigger. The entire workflow runs without any cost, no credit card required, and requires zero maintenance.

The trade-off is clear: this only handles simple, structured data. When I tried automating a client onboarding process involving PDFs and email attachments, the free tier’s 1,000 operation limit per month capped the workflows at 50 tasks — too few for my needs. But for routine data aggregation like mine, it’s perfect. The key is keeping tasks narrow and predictable. No paid tools, no subscriptions, just pure script logic doing the heavy lifting. It’s not for everything, but for what it does, it’s free and flawless.
