# Automation side hustles

# How I Built a Passive Income Stream With No-Code Automation (And The One Thing That Almost Broke It)

I used to think "automation" meant writing complex Python scripts or setting up intricate Jenkins pipelines. It didn’t. For me, it meant connecting two simple apps so they could talk to each other without me touching a keyboard.

My side hustle isn’t a complex SaaS platform. It’s a simple service: **Automated Lead Enrichment for Small Agencies.**

Here is exactly how I built it, the tools I used, the specific numbers involved, and the one trade-off that keeps me up at night.

## The Problem I Solved

Small marketing agencies often get leads from Facebook Ads or LinkedIn. These leads come in as raw data: name, email, maybe a company URL. The agency’s sales team then has to manually go to LinkedIn, find the person, see their job title, and update the CRM. It’s tedious, slow, and expensive.

I decided to automate that specific step.

## The Tech Stack (Simple & Cheap)

I didn’t write code. I used three tools:

1.  **Zapier** (Free Tier): To trigger the automation.
2.  **Hunter.io** (Free Tier): To find the email address.
3.  **Google Sheets** (Free): As the database.

### Step 1: The Trigger
I created a Zap that triggers when a new row is added to a Google Sheet. This sheet is shared with the agency. When their sales rep adds a new lead (Name, Company, Website), the Zap fires.

### Step 2: The Enrichment
The Zap sends the company website to Hunter.io’s API. Hunter returns the most likely email address for that domain.

### Step 3: The Update
The Zap takes that email and writes it back into the Google Sheet, in the column next to the lead’s name.

That’s it. No code. No servers. No maintenance.

## The Numbers

-   **Cost to me:** $0/month (all tools on free tiers).
-   **Time to build:** 45 minutes.
-   **Time per lead:** ~3 seconds.
-   **What I charge:** $50/month per agency for access to this sheet + 10 hours of "manual" oversight (which is actually just monitoring the Zap).
-   **Current clients:** 3 agencies.
-   **Monthly revenue:** $150.

It’s not a fortune. But it’s pure profit. I spent 45 minutes once, and now I make $150 every month while I sleep.

## The One Honest Limitation

The biggest flaw in this system is **accuracy**.

Hunter.io is great, but it’s not perfect. It guesses the email format based on the company’s domain. If the company uses a weird email format (like `first.last@company.com` instead of `first@company.com`), the Zap might pull the wrong email.

I have to manually review the sheet once a week to fix any errors. If I had 1,000 leads a day, I’d be drowning in corrections. This system works because I limit the volume. I don’t sell "unlimited leads." I sell "accurate, enriched leads for up to 50 leads per month."

That limitation is actually a feature. It keeps the quality high and my workload low.

## How You Can Start

1.  Sign up for a free Zapier account.
2.  Create a Google Sheet with columns for: Name, Company, Website, Email.
3.  Create a Zap: Trigger = Google Sheets (New Row). Action = Hunter.io (Find Email).
4.  Test it with one lead.
5.  Share the sheet with a friend who runs a small agency. Offer to do it for free for one week.
6.  If they like it, charge $50/month.

## Why This Works

Most people overcomplicate automation. They try to build a bot that does everything. I built a bot that does *one* thing: finds an email.

The key is to find a small, repetitive task that your target audience hates doing. Then, automate just that task. Don’t try to replace the whole workflow. Just make one part of it faster.

That’s how I turned 45 minutes of work into $150 a month. And I’m still doing it.
