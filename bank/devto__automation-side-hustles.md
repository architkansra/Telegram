# Automation side hustles

** Identify a high‑frequency, low‑effort task. In my case it was pulling daily price data for 500 niche products and sending a personalized email to potential buyers.

**Step 2** Choose a tool that matches the skill set. I used a no‑code platform (Make) because it offers visual workflows, integrates with Google Sheets, and requires only basic JSON handling.

**Step 3** Set up the trigger. I configured Make to run the scenario every 12 hours, pulling the latest product listings from a public API and storing the rows in a Google Sheet.

**Step 4** Build the action. Using the same scenario I added a “filter” module that selects products with a price change greater than 5 %. Then a “send email” module uses a Gmail account with a template that includes the product name, old price, new price, and a short call‑to‑action link.

**Step 5** Test and monitor. I ran a 48‑hour pilot, verified that 45 emails were sent without errors, and set up a Slack webhook that posts a summary each morning. The sheet now contains over 15 000 rows, and the email open rate averages 22 %.

**Tools and numbers**  
- Make (formerly Integromat) – $12/month plan, 1 000 operations per month.  
- Google Sheets – free, unlimited cells.  
- Gmail API – free up to 10 000 emails/month.  
- Python script (optional) – runs on a free Heroku tier, processes 200 KB of JSON per run.

**Limitations**  
The biggest trade‑off is the recurring platform fee; if the volume of data drops below 200 items per day, the $12 cost becomes disproportionate, reducing net profit. Additionally, the workflow depends on the stability of the third‑party API; any downtime halts data collection until the issue is resolved.

By following these concrete steps, you can replicate a similar automation side hustle without needing to write extensive code, while staying aware of the financial and reliability constraints that come with relying on external services.

# Automating Your Side Hustle: A Practical Blueprint

I discovered that a repetitive task in my freelance graphic design work could be turned into a revenue stream by automating data collection and client outreach. The process took three days to design, and the resulting system now generates about $350 each month with a monthly platform fee of $12.

**Step 1** Identify a high‑frequency, low‑effort task. In my case it was pulling daily price data for 500 niche products and sending a personalized email to potential buyers.

**Step 2** Choose a tool that matches the skill set. I used a no‑code platform (Make) because it offers visual workflows, integrates with Google Sheets, and requires only basic JSON handling.

**Step 3** Set up the trigger. I configured Make to run the scenario every 12 hours, pulling the latest product listings from a public API and storing the rows in a Google Sheet.

**Step 4** Build the action. Using the same scenario I added a “filter” module that selects products with a price change greater than 5 %. Then a “send email” module uses a Gmail account with a template that includes the product name, old price, new price, and a short call‑to‑action link.

**Step 5** Test and monitor. I ran a 48‑hour pilot, verified that 45 emails were sent without errors, and set up a Slack webhook that posts a summary each morning. The sheet now contains over 15 000 rows,
