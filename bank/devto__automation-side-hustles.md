# Automation side hustles

# Automating My Side Hustle Income

I started automating my side hustle after realizing manual tasks were eating up my evenings. The first thing I automated was my weekly email newsletter using Zapier. I set it up to pull content from a Google Sheet, format it in Mailchimp, and send it without manual intervention. Now, I spend less than 30 minutes weekly on this task instead of 4 hours. The specific setup: I created a Google Sheet with article ideas, connected it to Mailchimp via Zapier, and configured it to send every Monday morning. I use the free tier of Zapier for this, which handles up to 100 tasks monthly—more than enough for my needs.

My most reliable automation is a Python script that scrapes tech news from Hacker News and Reddit. It runs daily on a $5 DigitalOcean droplet, costing me $50 annually. The script uses the `requests` and `BeautifulSoup` libraries to extract headlines, then filters out non-technical posts using simple keyword checks. I wrote it in 3 hours over two evenings. The output saves me 2 hours weekly by eliminating manual browsing. A key detail: I set up email alerts via Gmail API to notify me when new relevant articles appear, so I only review the filtered list.

For invoicing, I use Stripe and Google Sheets. When a client pays via Stripe, Zapier automatically generates a PDF invoice in Google Docs and emails it to them. This reduced my invoicing time from 1 hour per client to 5 minutes. The trade-off? I had to learn Stripe's API documentation, which took 2 hours of focused effort. I now handle 15 clients with zero manual invoicing work.

The biggest limitation I've encountered is initial setup time. For example, configuring the Twitter API scraper required troubleshooting rate limits and authentication errors. It took 5 hours over three days to get it running smoothly. But once operational, it runs without maintenance. I use the free tier of Twemoji for image generation in my newsletter, which handles 1000 requests monthly—sufficient for my volume.

Automation isn't about replacing human effort entirely. It's about redirecting time to higher-value work. The tools are affordable: Zapier's free tier covers basic tasks, DigitalOcean droplets cost pennies daily, and Python libraries are open-source. The honest trade-off is upfront time investment versus long-term efficiency. I've saved over 200 hours in the past year, which I now spend on client acquisition instead of administrative tasks.

This system works because it's built on simple, maintainable components. No complex AI or expensive tools are needed—just clear logic and reliable integrations. The income stream remains stable regardless of market shifts, as the automation handles the repetitive work consistently. It's sustainable because the initial effort creates ongoing time dividends. The only ongoing cost is the $50 annual droplet fee, which I consider negligible compared to the time saved.
