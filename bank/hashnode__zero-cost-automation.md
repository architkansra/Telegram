# Zero-cost automation

# Building a Zero-Cost Automation Engine with Free Tier Tools

I used to spend hours every week manually copying data from emails into spreadsheets, then formatting that data for reports, and finally emailing the results to my team. It was tedious, prone to human error, and frankly, boring. I decided to build a fully automated workflow that costs me nothing but time to set up, using only free-tier tools. Here is exactly how I did it, the specific tools I chose, and one major limitation you need to know about before you start.

### The Core Stack

My automation relies on three free components that work together seamlessly:

1.  **Make (formerly Integromat) Free Plan**: This is the brain of the operation. The free tier allows 1,000 operations per month and 2 scenarios running simultaneously. For most small business workflows, this is more than enough.
2.  **Google Sheets**: The database. It’s free, reliable, and easy to read.
3.  **Gmail (via IMAP/SMTP or API)**: The input and output channel.

### Step 1: Setting Up the Trigger

I started by creating a new scenario in Make. I added a Gmail module and configured it to watch for emails with a specific label (e.g., "Invoice Received"). The trigger is set to poll every 15 minutes. This means the system checks for new emails every quarter-hour. It’s not real-time, but for most non-urgent tasks, it’s sufficient and saves API calls.

### Step 2: Parsing the Data

Once an email is detected, Make extracts the attachment (usually a PDF or CSV) and the email body. I used a parser module to extract specific fields like "Invoice Number," "Amount," and "Date." If the email doesn’t contain these fields, the scenario stops, and I get a notification. This prevents garbage data from entering my spreadsheet.

### Step 3: Writing to Google Sheets

The parsed data is then pushed into a specific Google Sheet. I created a sheet called "Invoices" with columns matching the extracted fields. Make adds a new row for each successful extraction. This creates a live, up-to-date database without me lifting a finger.

### Step 4: Generating and Sending Reports

Here’s where the automation gets powerful. I set up a second scenario that triggers once a week (on Mondays at 9 AM). This scenario reads all rows from the "Invoices" sheet, calculates the total amount, and formats a summary table. It then sends an email to my team with the summary attached.

### The Honest Limitation: Error Handling

The biggest drawback of using free-tier automation tools is error handling. When a scenario fails (e.g., an email format changes slightly), Make sends you an email notification. However, it doesn’t automatically retry or fix the issue. You have to manually intervene to correct the data and rerun the scenario. This means you need to check your automation dashboard at least once a week to ensure everything is running smoothly. It’s not entirely "set and forget," but it’s still far less work than manual entry.

### Why This Works

This system eliminates repetitive tasks, reduces errors, and provides real-time data access. By using free tools, I’ve reduced my operational costs to zero, aside from the time spent building and maintaining the scenarios. It’s a simple, effective way to automate routine tasks without breaking the bank.

### Getting Started

If you want to replicate this, start with Make’s free tier. Connect your Gmail and Google Sheets accounts, and build a simple scenario to test the flow. Once you’re comfortable, expand to more complex workflows. The key is to start small and iterate.
