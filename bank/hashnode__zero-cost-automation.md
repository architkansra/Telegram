# Zero-cost automation

# Building a Zero-Cost Automation Engine: How I Cut My Monthly SaaS Bill to $0

I used to spend over $150 a month on a stack of disconnected tools. I had a project management board, a separate CRM, an email marketing platform, and a spreadsheet for tracking leads. It was a classic case of tool sprawl. I was paying for features I barely used, and worse, I was manually copying data from one app to another every single day.

The turning point came when I realized that "free" doesn't have to mean "cheap and clunky." By stitching together a few robust, free-tier APIs and a simple automation engine, I built a workflow that handles lead capture, notification, and basic follow-up without a single monthly subscription fee.

Here is exactly how I built it, the specific tools I used, and the one trade-off you need to accept to keep costs at zero.

### The Core Stack

To keep costs at zero, I relied on three pillars: a free-tier automation platform, a free database, and a simple web hook.

1.  **The Automation Hub: n8n (Self-Hosted or Cloud Free Tier)**
    I chose n8n because its free tier allows for a generous number of executions per month, and its visual workflow builder is intuitive. If you have a bit of technical know-how, you can self-host it on a cheap VPS, but for pure zero-cost, their cloud free tier is sufficient for small-to-medium workflows. It acts as the brain, connecting different services without needing a paid integration layer like Zapier.

2.  **The Database: Airtable (Free Tier)**
    Instead of paying for a dedicated CRM, I used Airtable’s free plan. It functions as a relational database with a spreadsheet interface. It’s perfect for storing lead information because it’s easy to read and export. The free tier allows up to 1,000 records per base, which is plenty for most small business automations.

3.  **The Trigger: GitHub Webhooks (Free)**
    I needed a way to trigger the automation without paying for a premium trigger service. I used a simple GitHub repository as the trigger source. When I push a specific file or update a status in my repo, it fires a webhook. This is completely free and reliable.

### The Workflow: Step-by-Step

Here is the exact flow I built to automate lead capture and notification.

**Step 1: The Trigger**
I set up a GitHub repository with a simple `index.html` file that acts as a landing page. When a user submits a form on this page, it sends a POST request to a specific endpoint. I used a free webhook service like `webhook.site` to capture the initial request and then forward it to n8n.

**Step 2: Data Parsing**
In n8n, I added an "HTTP Request" node to receive the data. The payload contained the user’s name, email, and message. I used a "Code" node (JavaScript) to parse this JSON data and clean up any whitespace or formatting issues. This ensures the data entering my database is clean.

**Step 3: Storing in Airtable**
I connected the "Airtable" node to my free Airtable account. I mapped the parsed fields to the corresponding columns in my Airtable base: `Name`, `Email`, and `Message`. This creates a new record every time a lead comes in.

**Step 4: Notification**
To keep myself informed without paying for email marketing tools, I used the "Telegram" node in n8n. I created a free Telegram bot and a channel. When a new record is created in Airtable, n8n sends a message to the Telegram channel with the lead’s details. This gives me instant, free notification on my phone.

**Step 5: Follow-Up (The Manual Step)**
Here is where the zero-cost model requires a slight human touch. I set up a scheduled trigger in n8n to run once a day. It checks the Airtable base for records that haven’t been marked as "Contacted." For each of these, it generates a pre-written email template (stored in a simple text file) and sends it via a free email service like MailerLite’s free tier (up to 1,000 subscribers). This ensures I don’t miss a lead, even if I’m busy.

### The One Trade-Off: Maintenance Overhead

The biggest trade-off with zero-cost automation is that you are the maintainer. With paid tools like Zapier or Make, you pay for their infrastructure to handle errors, retries, and updates. With n8n and free APIs, if an API changes its endpoint or rate limits, you need to update your workflow.

For example, when GitHub updated their webhook signature verification process, I had to spend an afternoon adjusting the n8n workflow to validate the signature correctly. This is a one-time cost of time, but it’s a recurring responsibility. If you value your time highly, this might feel like a hidden cost. However, for most small businesses or solopreneurs, the time spent maintaining a free workflow is far less than the monthly subscription fees.

### Why This Works for Evergreen Content

This automation isn’t tied to any specific holiday or trend. It’s a fundamental business process: capturing leads and notifying the team. Whether it’s January or December, the workflow functions the same way. By using free, widely adopted tools, I’ve created a system that is resilient and scalable without increasing costs.

### Getting Started

If you want to replicate this:

1.  Sign up for a free n8n account.
2.  Create a free Airtable base with columns for Name, Email, and Message.
3.  Set up a free Telegram bot and channel.
4.  Build the workflow: GitHub Webhook -> HTTP Request -> Code Node -> Airtable -> Telegram.
5.  Test it by submitting a form on your landing page.

You’ll have a fully functional automation system that costs nothing but your time to set up. It’s a powerful way to start automating without the financial risk of a subscription.
