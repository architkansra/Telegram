# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

## Identify the repetitive tasks

I spend time on tasks like:

- Pulling daily sales data from Shopify and formatting it into a Google Sheet.
- Sending weekly performance emails to my email list.
- Updating a Trello board with new client inquiries from a form.

## Choose a low‑code automation platform

I started with Zapier because it required no code and integrated directly with Shopify, Gmail, and Trello. Later I moved part of the workflow to Make (formerly Integromat) for more complex branching.

## Build the first automation

1. **Create a Zap** in Zapier.  
2. **Trigger**: "New order" in Shopify.  
3. **Action 1**: "Create row" in Google Sheets using the "Create Spreadsheet Row" action.  
4. **Action 2**: "Send email" via Gmail with a template that pulls the order details from the sheet.  
5. **Test** the Zap with a sample order; the sheet updates and the email arrives within seconds.

## Add a second layer with Make

For more nuanced logic, I built a scenario in Make:

- **Watch** for new rows in the Google Sheet (trigger).  
- **Filter** rows where the "product type" equals "digital download".  
- **Update** a Discord channel with a notification.  
- **Delay** 24 hours, then **send** a follow‑up email via Gmail.

I used the built‑in "Router" module to split the flow based on product type, which saved me from writing separate Zaps.

## Concrete numbers and tools

- **Tools**: Shopify, Google Sheets, Gmail, Zapier (free tier), Make (free tier), Discord webhook, Python 3.10 (for a custom script that scrapes a public API).  
- **Time investment**: Initial setup took ~4 hours; each subsequent tweak required ~15 minutes.  
- **Cost**: Zapier free tier covers up to 100 tasks per month; Make free tier allows 1,000 operations, enough for a modest side hustle.  

## One honest limitation

The biggest trade‑off is ongoing maintenance. Automations can break when a service changes its API or when a required field is removed. I spend roughly an hour each month reviewing error logs and updating steps, which eats into the time I hoped to save.

## Steps to replicate the workflow

1. List every repetitive task you perform weekly.  
2. Map the data flow: which app creates the data, which app consumes it.  
3. Pick a platform that supports all required connectors.  
4. Build a simple trigger‑action chain for the most time‑consuming step.  
5. Test with a real sample, then add filters or delays as needed.  
6. Document the steps in a short markdown file for future reference.  

By following these concrete steps, you can turn hours of manual work into a reliable, low‑maintenance system that keeps your side hustle humming while you focus on growth.
