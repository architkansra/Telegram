# Automation side hustles

# Automation Side Hustles  

I run a side hustle that automates repetitive tasks for small businesses, freeing their owners to focus on growth.  

**Project example:** I built a Python script that pulls product listings from five supplier CSV files, normalizes the data, and writes it to an Airtable base. The script runs on a free‑tier AWS Lambda and completes the entire batch in under 5 minutes, saving my clients about 10 hours of manual work each month. I charge $25 per batch, which translates to roughly $300 in monthly recurring revenue.  

**Steps I follow:**  
1. Define the exact data fields the client needs.  
2. Choose a tool that integrates easily with the source format – I use pandas for CSV handling and the Airtable API for storage.  
3. Write the script, test it on a sample file, and add error‑handling for missing columns.  
4. Deploy the script to AWS Lambda, set a daily trigger, and monitor logs through CloudWatch.  
5. Deliver a short report to the client showing the time saved and the data in their Airtable base.  

**Tools and numbers:**  
- Python 3.11 with pandas and requests libraries.  
- Airtable API, which I access via the `airtable-python-wrapper` package.  
- AWS Lambda (free tier) for hosting, costing $0.  
- I bill clients based on the number of source files processed – $25 per file, with a minimum of two files per month.  

**Limitation:** The biggest trade‑off is the initial learning curve; I spent around 30 hours mastering the API integrations and debugging edge cases before the first client payment arrived, which delayed my first payout. This upfront time investment is a necessary cost for reliability.  

By keeping the workflow scripted and using free cloud services, I maintain a low overhead while delivering consistent value, making this automation side hustle sustainable over the long term.
