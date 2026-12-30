# Automation side hustles

# Automating Your Side Hustle  

I’ve turned a handful of simple automations into reliable side income. Below is the exact workflow I used, the tools I chose, the numbers that matter, and the single trade‑off I’ve learned to live with.  

## Choosing a Niche  

I focused on **automated social media posting** for small businesses that lack a dedicated marketer. The niche is broad enough to have demand, yet specific enough to keep the automation logic simple.  

## Building the Pipeline  

1. **Data source** – A Google Sheet with columns for *date*, *copy*, *image URL*, and *platform*.  
2. **Automation platform** – Make.com (formerly Integromat). I created a scenario that runs every 15 minutes, checks for new rows, and triggers the appropriate API calls.  
3. **Twitter posting** – I used the Twitter API v2 with a Python script hosted on a cheap Heroku dyno (free tier). The script reads the sheet row, formats the tweet (max 280 characters), attaches the image, and posts.  
4. **Instagram posting** – Because the Instagram API is more restrictive, I used a third‑party service, **Later**, which accepts a webhook from Make.com. I paid $15 per month for the basic plan.  
5. **Monitoring** – I set up a simple Slack webhook in Make.com to alert me if any post fails, and I log each successful post to a separate Google Sheet for revenue tracking.  

## Numbers That Matter  

| Item                     | Cost (per month) | Time Investment (initial) | Expected Output |
|--------------------------|------------------|---------------------------|-----------------|
| Make.com scenario        | $19.99           | 4 hours (setup)           | 300 posts       |
| Heroku dyno (free tier)  | $0               | 2 hours (code)            | 300 posts       |
| Later plan               | $15.00           | 1 hour (webhook config)   | 150 posts       |
| **Total monthly expense**| **$34.99**       | **≈7 hours**              | **≈450 posts**  |
| Affiliate revenue per post (average) | $0.10 | — | $45.00 |
| Net profit after expenses | — | — | **$10.01** |

In the first month I posted 450 times, earned $45 in affiliate revenue, and walked away with a $10 profit after covering the $34.99 service fees. The profit margin is modest, but the work is fully automated after the initial setup.  

## Steps to Replicate  

1. **Create the Google Sheet** – List your content ideas, schedule dates, and URLs. Keep the sheet simple; extra columns just add complexity.  
2. **Sign up for Make.com** – Use the free tier to test; upgrade only when you need higher task limits.  
3. **Build the scenario** –  
   - *Trigger*: “Watch new rows in Google Sheet”.  
   - *Filter*: “Only continue if the ‘status’ column = ‘pending’”.  
   - *Action*: “Run JavaScript code” that formats the tweet and calls the Twitter API.  
   - *Action*: “HTTP request” to Later webhook for Instagram (if applicable).  
   - *Action*: “Update row” to set status = ‘posted’.  
4. **Write the posting script** – Use the official Twitter API client
