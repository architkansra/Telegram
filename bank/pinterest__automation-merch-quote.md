# Automation merch quote

# How to Automate Your Merch Quotes: A Step-by-Step Guide for Designers

I used to spend hours every week manually calculating prices, checking margins, and emailing quotes to clients for custom merchandise. It was tedious, prone to human error, and it kept me from actually designing. Last year, I built a simple automation system that handles the heavy lifting, and it has been a game-changer for my workflow.

Here is exactly how I set it up, the tools I use, and the one trade-off you need to be aware of.

## The Problem with Manual Quoting

When you’re selling custom mugs, t-shirts, or posters, the cost varies based on:
*   **Product type** (mug vs. hoodie)
*   **Print method** (DTG vs. screen print)
*   **Quantity tiers** (10 units vs. 100 units)
*   **Design complexity** (simple logo vs. full-color artwork)

Doing this manually means you’re always one email away from a pricing mistake.

## The Solution: An Automated Quote Generator

I built a system using **Zapier** (for automation) and **Google Sheets** (as the database). Here’s how it works:

### Step 1: Create a Product Database in Google Sheets
I created a sheet with the following columns:
*   Product Name
*   Base Cost
*   Print Cost per Unit
*   Minimum Order Quantity
*   Price per Unit (calculated formula)

I used a simple formula like `=(Base Cost + (Print Cost * Quantity)) * 1.2` to ensure a 20% margin. This sheet becomes your single source of truth.

### Step 2: Build a Simple Web Form
I used **Tally.so** (free tier) to create a form where clients can select:
*   Product type
*   Quantity
*   Design file upload (optional)

The form automatically sends the data to Google Sheets via Zapier.

### Step 3: Automate the Calculation
Using **Zapier**, I set up a trigger: “When a new row is added to Google Sheets.”
The action: “Run a Google Sheets formula” or “Send an email with the calculated total.”

I configured Zapier to pull the quantity from the form, look up the base cost in the sheet, apply the margin formula, and email the quote directly to the client.

### Step 4: Add a Human Touch
The automation sends the quote, but I added a step where I receive a notification if the order is over $500. This allows me to personally reach out for high-value clients, ensuring the relationship feels human even if the pricing is automated.

## Tools I Use
*   **Zapier**: For connecting the form to the spreadsheet and email.
*   **Google Sheets**: For storing product costs and calculating margins.
*   **Tally.so**: For creating the client-facing form.
*   **Gmail**: For sending the automated quotes.

## One Honest Limitation

The system works perfectly for standard products. However, it struggles with **custom design complexity**. If a client’s artwork requires special handling (e.g., metallic ink, spot UV, or complex layering), the automated quote might be off by 10-15%.

**My fix:** I added a checkbox in the form for “Complex Design?” If checked, the automation adds a flat $25 “complexity fee” to the quote. It’s not perfect, but it covers most edge cases without requiring me to manually review every single order.

## Why This Works

1.  **Speed:** Quotes go out in seconds, not hours.
2.  **Accuracy:** No more math errors.
3.  **Scalability:** I can handle 100 orders a day without hiring extra staff.

If you’re spending more than 5 hours a week on quotes, this system pays for itself in the first week. Start small, test it with a few products, and expand from there.
