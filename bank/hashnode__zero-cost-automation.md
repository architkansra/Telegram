# Zero-cost automation

# Zero-Cost Automation: Build Your Free Workflow Engine

I automate repetitive tasks without spending a single dollar by chaining free tools together. The key is using services that offer genuine zero-cost tiers without hidden fees.

First, I connect Gmail to Google Drive using Zapier's free tier. When an email with a PDF attachment arrives, Zapier automatically saves it to a specific folder in Drive. I set up this "Zap" by selecting Gmail as the trigger (new email with attachment) and Google Drive as the action (save file). The free tier handles up to 100 tasks per month without requiring a credit card.

Second, I automate social media scheduling with Buffer's free plan. I create a Google Sheet with post content and timestamps. Using Zapier, new rows in the sheet trigger Buffer to schedule posts across Twitter and LinkedIn. This eliminates manual copy-pasting, and the free tier covers 10 scheduled posts per month.

Third, I back up website files using GitHub Actions. Every night, a free GitHub Action runs a script that compresses my site files and pushes them to a private repository. I configure this by writing a simple YAML file in my repo's `.github/workflows` directory that triggers on a schedule.

The most significant limitation is the need for manual intervention every few months. Some free tools require re-authentication to maintain active connections, which pauses automation until I log in and approve the reconnection. This interrupts the "set and forget" promise but keeps the system running without cost.

This approach has saved me over 10 hours monthly across email management, social scheduling, and backups. By using only free tools with no subscriptions, I maintain full control while avoiding recurring expenses. The trade-off is occasional manual check-ins, but for zero cost, it's a reliable workflow engine that never requires payment.
