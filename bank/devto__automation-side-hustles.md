# Automation side hustles

# Automating Side Hustles for Consistent Income

I identified a repeatable process that could be handled entirely by an automation platform, eliminating the need for daily manual work. First, I selected a niche product line with steady demand and set up a simple storefront using Shopify. Then, I connected the store to a Google Sheet that logs each sale, using the built‑in webhook feature. Next, I built a Make.com scenario that watches the sheet for new rows, looks up product margins in an Airtable base, and calculates the net profit. Finally, the scenario sends a Slack notification and updates a personal dashboard on Notion.

The workflow consists of three core steps:

1. **Trigger** – a Shopify webhook fires whenever an order is completed, adding a record to the Google Sheet.
2. **Processing** – Make.com pulls the new row, queries the Airtable margin table, performs the calculation (sale price minus product cost, platform fees, and shipping), and writes the result back to the sheet.
3. **Alert** – a Slack message is posted with the profit figure, and the Notion page reflects the updated total.

I used the following tools and costs:

- **Shopify Basic plan** – $29 per month.
- **Google Workspace** – $6 per user per month (one user).
- **Make.com** – $9 per scenario, with three scenarios active, totaling $27 per month.
- **Airtable Plus** – $12 per month for the margin lookup base.
- **Notion Personal Pro** – $5 per month.

All together, the monthly operating cost is roughly $59. The initial setup required about eight hours of configuration, including testing each webhook and mapping fields.

The side hustle generates a profit of $250 per sale after all deductions. With an average of two sales per week, the net monthly earnings approach $2,000, while the ongoing expense remains under $60, yielding a profit margin above 95 %.

**Limitation** – The biggest trade‑off is the upfront time investment and the subscription fees for the automation service; if sales volume is low, the fixed costs can outweigh the earnings.
