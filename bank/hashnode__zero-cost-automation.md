# Zero-cost automation

# Building a Zero-Cost Automation Workflow: My Hands-On Experience

I used to spend hours every week manually copying data from emails to spreadsheets, tagging leads in my CRM, and posting updates to social media. It was tedious, repetitive, and prone to human error. Then I decided to build a completely free automation workflow using tools that don’t require a credit card or a subscription. Here is exactly how I did it, the specific tools I chose, and the one trade-off I had to accept.

## The Core Stack

My automation relies on three free-tier tools that work seamlessly together:

1.  **Make (formerly Integromat):** For the logic and data movement.
2.  **Google Sheets:** As the database and trigger source.
3.  **Gmail:** As the input source.

All three offer generous free plans that are sufficient for small to medium-sized personal or small business workflows.

## Step 1: Setting Up the Trigger in Google Sheets

I started by creating a new Google Sheet to act as my "inbox." I set up columns for:
*   Date Received
*   Subject Line
*   Sender Email
*   Status (Pending, Processed, Archived)

I then used Google Apps Script (built into Sheets) to watch for new rows. However, to keep it simple and visual, I used **Make** to monitor a specific Google Sheet for new rows. Make’s free plan allows 1,000 operations per month, which is plenty for low-volume automation.

## Step 2: Connecting Make to Gmail

In Make, I created a new scenario. I added the **Gmail** module and selected "Watch Emails" as the trigger. I configured it to look for emails with a specific label (e.g., "Auto-Process") or from a specific sender. This ensures that only relevant emails trigger the workflow.

## Step 3: Processing the Data

Once an email is detected, Make passes the data to the next step. I used the **Google Sheets** module to add a new row to my tracking sheet. This includes:
*   The email’s subject line.
*   The sender’s email address.
*   A timestamp.
*   A placeholder for "Status."

This step is crucial because it creates a single source of truth. All automated actions are logged here.

## Step 4: Adding Logic and Notifications

Here’s where the real power comes in. I added a **Router** in Make to handle different types of emails. For example:
*   If the email contains the word "Invoice," it routes to a folder for accounting.
*   If it’s from a specific client, it routes to a notification channel.

I used **Telegram** (free) to send a notification to my phone when a high-priority email arrives. This is faster than checking email constantly.

## Step 5: The One Honest Limitation

The biggest trade-off with this zero-cost setup is **error handling**. Make’s free plan doesn’t include advanced error recovery or complex retry logic. If an API call fails, the scenario stops, and you have to manually restart it. In a paid plan, you’d get automatic retries and detailed error logs. For my use case, I simply check my Make dashboard once a day to ensure no scenarios failed. It’s a small price to pay for zero monthly costs.

## Why This Works

*   **No Hidden Costs:** All tools have free tiers that scale with usage.
*   **Visual Builder:** Make’s drag-and-drop interface makes it easy to see how data flows.
*   **Flexibility:** You can easily add new triggers or actions as your needs grow.

## Getting Started

1.  Sign up for a free Make account.
2.  Connect your Google Sheets and Gmail accounts.
3.  Build a simple scenario: Watch Gmail → Add Row to Sheets → Send Telegram Notification.
4.  Test it with one email.
5.  Iterate and add more complexity as needed.

This workflow has saved me at least 5 hours a week. It’s not perfect, but it’s free, reliable, and entirely under my control. If you’re looking to automate without spending money, start here.
