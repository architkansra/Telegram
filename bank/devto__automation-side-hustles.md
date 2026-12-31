# Automation side hustles

# Automating Your Side Hustle Income

I discovered that a modest side hustle can become a reliable stream of passive cash when I automate the repetitive parts. The first project I built was a freelance data entry service that runs entirely from a Google Sheet, a Zapier workflow, and a Python script hosted on a $10‑per‑month DigitalOcean droplet.

The sheet is the single source of truth. I set up a simple form that new clients fill out, and Zapier watches for new rows. When a row appears, Zapier creates a Trello card, assigns it to me, and sends an email reminder. The Python script, scheduled with GitHub Actions to run every 24 hours, reads the Trello card, calculates the hourly rate (I charge $25 per hour), generates a Stripe invoice, and triggers a SendGrid email with the payment link. In the past month the system has processed an average of 30 new leads, resulting in roughly $750 of billable hours and $500 net profit after the $10 hosting cost.

A second automation I run is an affiliate niche site that pulls product data via the Amazon Product Advertising API. I use Hugo to generate a static site, which I deploy to Netlify (free tier). A nightly cron job on a $5‑per‑month Linode instance runs a Node.js script that fetches the latest product listings, updates the markdown files, and pushes the changes back to the repo. The site earns about $300 per month in commissions, and the only ongoing expense is the $5 server fee.

The main limitation I’ve encountered is that any change to the API or to the third‑party service (Zapier, Stripe, SendGrid) can break the script, requiring me to intervene and patch the code. This trade‑off means that while the automation saves me hours each week, I must allocate time each month for maintenance to keep the income flowing.
