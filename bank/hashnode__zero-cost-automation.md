# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow that runs without spending a cent. The system handles data collection, formatting, and posting to multiple platforms.

## Set up a free trigger
I use a public RSS feed as the source of new content. A GitHub Action is configured with a `schedule` event that fires every hour (`0 * * * *`). The Action runs a lightweight Python script that fetches the feed, extracts the latest entry, and stores the URL in a text file within the repository. This step costs nothing and runs on GitHub’s free tier.

## Process the data
The script parses the article title and content, then writes a markdown file to a dedicated `posts` folder. I use the `markdown` library to clean HTML tags and the `python‑rss‑feed` package to parse the RSS. The file includes front‑matter with tags such as `title`, `url`, and `date`. All operations run in under 0.2 seconds and use less than 5 MB of RAM.

## Automate posting
I deploy a second GitHub Action that triggers on a `push` event to the `posts` folder. The Action runs a Node.js script hosted on a free Railway instance. The script reads the markdown file, extracts the title and URL, and calls the APIs of three platforms (Medium, Dev.to, and a personal blog) using their respective REST endpoints. Each API call consumes fewer than 1000 requests per month on the free tier, so the total monthly quota remains well below the limit.

## Monitor and maintain
A simple health check is added to the first Action: it pings a free UptimeRobot endpoint after each run. If the ping fails, I receive an email alert. The monitoring service runs on a free tier with a 5‑minute check interval, costing nothing.

## One honest limitation
The trade‑off is that the free hosting tier for the Node.js script caps the number of concurrent executions at 1000 per month. If I exceed that limit, new posts are delayed until the next month’s quota resets. To mitigate this, I batch posts when the feed provides multiple entries, ensuring the total number of API calls stays within the free allowance.
