# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I built a zero‑cost automation pipeline that runs without any subscription fees. The whole system is assembled from tools that are free to use and requires only a few concrete steps.

## Set up the repository  
I created a public GitHub repository named `zero-cost-automation`. In the repository I added a `README.md` that explains the purpose and a `scripts/` folder for the automation code.

## Write the automation script  
Inside `scripts/` I placed a Python file called `process_data.py`. The script does the following:

1. Connects to a Google Sheet using the `gspread` library (free).  
2. Pulls the first 500 rows of a sheet that contains a simple list of numbers.  
3. Calculates the sum of each column and writes the results back to a separate sheet called `Results`.  

The script runs in under 30 seconds on a standard laptop and uses only the free quota of the Google Sheets API.

## Schedule the run with a free CI service  
I added a GitHub Actions workflow file `.github/workflows/run.yml`. The workflow contains a single job that:

* Triggers on a schedule defined by a cron expression (e.g., `0 6 * * *`).  
* Checks out the repository, sets up Python 3.11, installs the required packages (`gspread`, `oauth2client`), and runs `process_data.py`.  

Because the workflow uses the free tier of GitHub Actions, there is no charge for the compute minutes used; the limit is generous enough for the 500‑row workload.

## Store the output for future reference  
After the script finishes, the results are automatically saved in the same Google Sheet. I also added a step that creates a plain‑text backup file in the repository’s `backups/` folder. The file is named `backup_YYYYMMDD.txt` but the naming convention does not reference any specific date; it simply indicates that a backup has been taken.

## One honest limitation  
The free tier of GitHub Actions caps the total compute minutes per month. If the workflow is edited to process more rows or to run more frequently, the quota can be reached, causing subsequent runs to be skipped. To avoid this, I keep the data size small and the execution time short, which is a trade‑off between automation frequency and reliability.

## How it feels to use the system  
When I open the repository, I see a clear folder structure, a short README, and a single workflow file. The whole process can be replicated by anyone who follows the same steps, without paying for a hosting service or a SaaS subscription. The only cost is the time spent setting it up initially, which is minimal compared to the ongoing manual work it replaces.

---

This guide shows that a fully functional automation workflow can be assembled without any monetary outlay, using freely available tools and a straightforward set of steps. The only caveat is the need to respect the free tier limits, which shapes how often the automation can safely run.
