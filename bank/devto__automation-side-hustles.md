# Automation side hustles

# Automating Your Side Hustle Income

I started my automation side hustle by picking a niche where repetitive data collection could be turned into a revenue stream. The first step was to identify a public API that provided the information I needed. I chose the OpenWeather API because it returned current conditions for any city in a simple JSON format. After obtaining an API key, I wrote a short Python script that called the endpoint for 100 cities every hour, stored the results in a Google Sheet, and sent an email alert when the temperature exceeded a threshold I set.

To make the workflow reliable, I used the `requests` library for HTTP calls, `pandas` to clean and filter the data, and the Google Sheets API to write rows. The script runs on a free-tier AWS Lambda function, which means I pay only for the compute time it actually uses. In the first month, the Lambda invocations cost less than $2, and the Google Sheet remained free within the usage limits.

The next automation was a Zapier workflow that turned the temperature alerts into a monetizable service. When the email arrived, Zapier added a row to a Mailchimp list, which triggered a pre‑written newsletter. I charged $5 for each subscriber who opted in, and the open rate averaged 30 %. With 30 new subscribers per cycle, the newsletter generated $150 in revenue. The entire chain required only a few minutes of setup and runs without manual intervention.

One concrete limitation I have encountered is the need to maintain the Python script. Every time the API changes its response structure, I must update the parsing logic, which can take several hours. This maintenance trade‑off reduces the time I can spend on acquiring new customers, but the script’s low cost and high reliability keep the overall profit margin healthy.
