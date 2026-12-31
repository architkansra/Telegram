# Automation side hustles

# Automating Your Side Hustle Income

I started by mapping out a repetitive task that ate up a few hours each week: pulling sales numbers from a CSV export, cleaning the data, and posting the totals to a Google Sheet that my clients check daily.

To automate it, I wrote a Python script (Python 3.11) that uses the `pandas` library to read the CSV, filter rows, calculate the totals, and then uses `gspread` to update the sheet. The script runs on a free‑tier AWS Lambda function triggered by a CloudWatch event every night. Because the Lambda execution stays under the free tier limits, the monthly cost is $0.00.

The workflow saves me roughly four hours of manual entry each week and lets me bill clients for the time I would have spent on the task. In the first month after deployment, I earned an extra $250 from the side hustle while the automation ran in the background.

**One honest limitation**  
The script depends on the APIs of the services it connects to; if any of those services change their authentication method, the script can break and require a manual fix. This trade‑off means I must monitor the integrations occasionally, which adds a small maintenance overhead. 

Overall, the key steps are:

1. Identify a high‑frequency, low‑complexity task that consumes time.
2. Choose a lightweight programming language and a set of libraries that you already know.
3. Host the script on a free‑tier serverless platform or a cheap VPS to keep costs near zero.
4. Set up a scheduled trigger so the script runs without manual intervention.
5. Test the end‑to‑end flow with a small data set before scaling up.

By following these concrete steps and using the specific tools mentioned, you can create an automation side hustle that generates recurring income with minimal ongoing effort. The only downside is the need to keep an eye on third‑party API changes, but that is a manageable trade‑off for the time saved.
