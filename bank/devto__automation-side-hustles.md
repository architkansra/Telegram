# Automation side hustles

# I Built a $3,200/Month Side Hustle Selling Zapier Workflows (And the Part Nobody Warns You About)

Three years ago I was a backend developer billing $45 an hour and watching my friends talk about "passive income" while I was fixing production bugs at 11 PM. The side hustle I actually stuck with wasn't passive at all — it was building automation workflows for small businesses, and it's the only one that ever paid more than my day rate per hour worked.

Here's the model, the numbers, and the catch.

## What I Actually Sell

I sell saved time. A client comes to me with a sentence like: "Every time someone fills out our contact form, I copy their info into the CRM, send a welcome email, and create a task in Asana. It takes 20 minutes and I do it 15 times a day."

I build a workflow that does all of that in under 2 seconds. Then I charge for it.

The tooling doesn't matter as much as people think. I use Make.com (formerly Integromat) for anything with branching logic, Zapier for clients who want to own and tweak the workflow themselves, and n8n for clients with data privacy concerns who need self-hosting. About 70% of my builds are Make.

## The Pricing That Actually Works

I stopped quoting hourly. The moment you quote hourly, the client starts mentally comparing you to a virtual assistant at $8/hour, and you lose.

Instead I price by outcome:

- **Simple trigger-action (1-2 steps):** $150–$300 flat. Takes me 30-45 minutes. Example: new Shopify order → Slack message to fulfillment channel.
- **Multi-step with filters:** $500–$1,200. Takes 3-6 hours. Example: form submission → enriched lead in HubSpot → Slack alert with lead score → task in ClickUp.
- **Full system (3+ interconnected workflows):** $2,000–$5,000+. Example: an onboarding system across Stripe, Notion, Gmail, and a custom webhook to their booking tool.

The sweet spot for volume is the middle tier. I take 4-6 of those a month and it lands right around $3,200.

## How I Find Clients (Without Cold DMs)

Cold outreach worked for about two months before I got tired of it. What actually stuck was a referral loop: I did the first three builds for free for a local marketing agency in exchange for them mentioning me to clients. One of those clients ran an e-commerce store, hired me for a $900 workflow, and then referred me to two other store owners in their mastermind group.

After that, I stopped chasing. I now post one case study a month on LinkedIn — just a screen recording of a workflow running with sensitive data blurred, plus a one-paragraph explanation of what it replaced. That's it. It brings in 2-3 inbound inquiries a month, and I close about half.

## The Tech Stack I Recommend Starting With

If you're starting from zero, don't learn five tools. Learn one. I'd pick Make.com because the visual builder teaches you the concepts (routers, filters, aggregators) that transfer to n8n and Zapier later. Budget one weekend to build 3-4 dummy workflows: a Gmail-to-Sheets logger, a Slack alert bot, a form-to-CRM sync, and a scheduled daily digest. You'll be 80% of the way there.

For finding real workflows to practice, go to r/n8n and r/MakeAutomations and look at what people are stuck on. Build those. Post the solutions. That's both your practice and your portfolio.

## The Honest Part

Here's what nobody tells you: the build is the easy part. The hard part is that workflows break. APIs change. A client renames a column in their spreadsheet and your mapping silently fails for three weeks. A Zapier connection expires and suddenly their lead capture stops working and they email you at 9 PM on a Saturday.

I handle this two ways. First, every build includes a 30-day free fix window, after which clients either pay $75/hour for fixes or sign a $150/month maintenance retainer. About a third of my clients take the retainer, which is where the real recurring money is. Second, I build failure alerts into every workflow — a Slack message to me if any step errors, so I find out before the client does.

The trade-off is that you're never fully off the clock. I've had a client's workflow break during a vacation because their CRM pushed an update. If you want truly passive income, this isn't it. If you want high-leverage income where your skills compound, it's one of the best things I've done.

## One Thing I'd Do Differently

I'd niche down earlier. I spent eight months building workflows for everyone — real estate agents, coaches, e-commerce stores, a dentist. The dentist workflow was identical to the e-commerce one with different field names. If I'd picked "e-commerce fulfillment automations" from day one, my case studies would've clustered, my referrals would've been warmer, and I'd have templates I could resell. I'm doing that now, but I lost a year of compounding.

If you're starting: pick one industry, build five workflows for it, and become the person who does that one thing. The automation skills are the same. The marketing gets 10x easier.
