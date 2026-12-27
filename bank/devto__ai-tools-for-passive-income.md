# AI tools for passive income

# AI Tools for Passive Income

I built a system that generates and publishes AI‑written articles without daily manual effort. The pipeline uses three core tools and a few concrete steps.

## Content Generation

- **OpenAI GPT‑3.5 API** – I send a prompt that requests a 500‑word piece on a niche topic. The API returns the text in under a second.
- **Python 3.11** – My script, saved as `generate.py`, calls the API, formats the output with simple markdown, and saves the file to a local `content/` folder.

## Automation

- **AWS Lambda** – The script runs on a schedule set by a CloudWatch event rule (once per day). No server management is required.
- **GitHub Actions** – A workflow triggers on the `push` event to the `content` branch, commits the new markdown file, and pushes to the repository. The repo is linked to a static site generator.

## Publishing

- **Hugo** – I use Hugo to convert the markdown files into static HTML pages. The theme is minimal, with a focus on readability and SEO.
- **Netlify** – The Hugo build output is deployed automatically from the `gh-pages` branch. Netlify provides HTTPS, CDN caching, and a free tier that handles the traffic for my modest readership.

## Monetization

- **Amazon Affiliate Links** – Within each article I insert affiliate links using a regex that replaces keywords (e.g., “best laptop”) with the corresponding Amazon product URL. The conversion rate is tracked via a custom UTM parameter.
- **AdSense** – Netlify redirects the site’s root domain to a Google AdSense‑enabled page, generating revenue from page views. The ad code is injected via a small JavaScript snippet in the Hugo layout.

## Monitoring

- **Zapier** – A Zap watches the AdSense dashboard for daily earnings and posts the total to a private Slack channel.
- **Google Sheet** – The Slack message updates a Google Sheet that also records the number of published articles and the total word count.

## Concrete Numbers

- The daily Lambda execution costs $0.08 on average.
- The static site receives roughly 1,200 page views per month, which translates to $12 in AdSense revenue and $8 in affiliate commissions.
- The script processes 30 articles per month, each taking about 0.5 seconds of API time.

## Limitations and Trade‑offs

The primary trade‑off is the initial development effort. Setting up the API integration, debugging the markdown formatting, and configuring the CI/CD pipeline required roughly 12 hours of work before the system ran reliably. Once live, the maintenance burden is low, but any change to the API or to the affiliate program can break the pipeline and require a quick fix. This upfront time investment is the main limitation I accept for the long‑term passive nature of the income.
