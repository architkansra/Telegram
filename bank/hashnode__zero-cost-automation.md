# Zero-cost automation

# Zero-Cost Automation: A Hands-On Guide

I have built a small automation ecosystem that runs entirely on free services. The goal is to eliminate manual steps without spending a dollar.

## 1. Identify the repetitive task  
I looked for a task that required the same action every day: pulling a CSV export from a cloud storage bucket and sending a short summary to my inbox. The data changes once per day, so a daily run is enough.

## 2. Choose a free tool  
I used **GitHub Actions** for the scheduling and execution, **Python 3** for the script, and **Gmail** for the email. All of these provide generous free tiers that cover my needs.

## 3. Write the script  
The Python script does three things:  
1. Downloads the latest CSV file from the storage bucket using a public URL.  
2. Opens the file, calculates the total number of rows and the sum of a specific column, and formats a one‑sentence summary.  
3. Sends the summary via Gmail using the `smtplib` library.

I kept the script under 30 lines and stored it in a private repository. No external libraries beyond the Python standard library are required, which keeps the footprint tiny.

## 4. Set up the workflow  
In the repository, I added a workflow file (`.github/workflows/daily.yml`) with the following steps:  
- **Trigger**: `schedule` with a cron expression `0 7 * * *` (run at 07:00 UTC).  
- **Job**: `python` runs on the default Ubuntu runner.  
- **Steps**: checkout the code, set up Python, install any needed packages (none in this case), and execute the script.  

The free tier grants 2,000 minutes of runner time per month, and this workflow consumes less than 30 minutes, leaving ample headroom.

## 5. Test and monitor  
After the first run, I checked the Gmail inbox for the summary and verified that the numbers matched the CSV. I also added a simple log line to the script that writes a timestamp to a file in the repository; the GitHub Actions UI shows the log for each run, so I can confirm success without extra monitoring tools.

## 6. Example of a second automation  
I also use **IFTTT** (free tier) to push new tweets from a specific account into a Google Sheet. The applet is limited to 5 applets and 100 actions per month, which is more than enough for my occasional posting schedule. The trade‑off is that the free plan does not allow custom filters; I must rely on the built‑in keywords.

## 7. Honest limitation  
The main limitation I face is the **execution cap** on free tiers. GitHub Actions caps the total minutes per month, and IFTTT caps the number of actions. If my workload grows, I will need to either self‑host the script on a low‑cost VPS or upgrade to a paid plan. This trade‑off is acceptable because the current free limits keep the cost at zero while still delivering reliable results.

## 8. Takeaway  
Zero‑cost automation is achievable by combining freely available services, a short script, and a scheduler. The process requires a modest amount of initial setup and a willingness to work within the constraints of free tiers, but the financial outlay remains nil.
