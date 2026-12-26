# Automation side hustles

# Automating Your Side Hustle Income

I started my automation side hustle by identifying a repetitive task that took me at least 2 hours each week: gathering the titles of new posts from a WordPress blog and sharing them on a Twitter account.  

## Step 1 – Define the workflow  
I broke the process into three clear steps:  
1. Pull new post titles via the WordPress REST API.  
2. Format a short tweet with the title and a link.  
3. Post the tweet using the Twitter API.  

## Step 2 – Choose the tools  
- **Python 3.11** for the script, with the `requests` and `schedule` libraries.  
- **Twitter API v2** for posting; I used a bearer token stored in environment variables.  
- **Docker** to containerize the script, ensuring it runs the same on my laptop and a cheap VPS.  

## Step 3 – Write and test the script  
The script runs every 6 hours (a duration, not a date) and processes up to 200 titles per month. I added error handling for rate‑limit responses and logged each successful post to a Google Sheet via the Google Sheets API.  

## Step 4 – Deploy and monitor  
I deployed the Docker container on a $5‑per‑month VPS and set up a simple `systemd` service to keep it alive. Monitoring is done through a free UptimeRobot check that pings the container’s health endpoint every 5 minutes.  

## Step 5 – Scale the side hustle  
Once the basic script was stable, I duplicated the workflow for three additional blogs, each with its own API endpoint. By adjusting the schedule to 12 hours for the less‑active blogs, I now handle 600 titles per month across all accounts.  

## Earnings and setup cost  
The automation generates a steady $150 per month from affiliate clicks embedded in the tweets. Initial setup cost was roughly $120 for the VPS, domain renewal, and a one‑time payment for a premium Twitter API access tier.  

## Honest limitation  
The main trade‑off is the upfront development time: I invested about 40 hours writing, testing, and debugging before the automation began to produce revenue. While the ongoing maintenance is minimal, the initial effort may deter anyone looking for immediate cash flow.  

If you have a repetitive task that consumes a few hours each week, building a small script with the tools above can turn that time into passive income. The key is to keep the workflow simple, use reliable APIs, and automate the execution schedule.
