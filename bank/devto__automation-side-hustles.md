# Automation side hustles

# Three Automation Side Hustles That Actually Pay — and What They Cost Me in Time and Money

I have been building automated income streams for about four years. Not the "passive income with zero effort" kind that people pitch on YouTube — the kind where you spend weeks building something, then spend a few hours per month maintaining it, and it returns somewhere between $200 and $3,000 per month depending on the project.

Here are three that have held up, what each one actually requires, and where they fall short.

---

## 1. Automated Price Monitoring for Affiliate Content

I run a niche site that tracks prices on camera equipment. Every morning at 4 AM, a Python script hits five retailer APIs, compares current prices against a rolling 30-day average, and if anything drops more than 12%, it generates a short deal post and pushes it to my site via the WordPress REST API.

**Stack:**

- Python with `requests` and `BeautifulSoup` for retailers without APIs
- PostgreSQL to store historical price data
- A cron job on a $5/month DigitalOcean droplet
- WordPress REST API for publishing
- Amazon Associates and B&H affiliate links woven into the posts

**What it earns:** Roughly $400–$600/month in affiliate commissions. Not life-changing, but it required maybe 40 hours of initial build time and about 2 hours per month of maintenance (mostly fixing selectors when retailers change their HTML).

**The limitation:** Google does not love sites that publish thin, templated content. I had to supplement the automated deal posts with 2–3 manually written in-depth reviews per month to keep the site's overall quality score respectable. If I stop writing anything by hand, rankings drop within 6–8 weeks. The automation handles distribution; it does not handle authority.

---

## 2. Automated PDF Report Generation for Local Businesses

I built a system that takes raw data from Google Business Profile insights (impressions, clicks, calls, direction requests) and generates a branded monthly PDF report for local businesses — dentists, plumbers, landscapers — who hate writing their own summaries.

**Stack:**

- Google Business Profile API to pull monthly metrics
- Python with `matplotlib` for charts
- `WeasyPrint` to render HTML templates into PDFs
- Stripe billing — I charge $49/month per client
- A simple Flask app where clients can log in and download past reports

**What it earns:** I have 23 clients. That is $1,127/month recurring. The initial build took about 60 hours. Maintenance is maybe 3–4 hours per month — mostly onboarding new clients and occasionally patching things when Google changes an API response format.

**The limitation:** Client churn. Small businesses cancel subscriptions constantly, especially in slower months. My average customer lifetime is about 7 months. That means I am always selling. The automation handles delivery beautifully, but it does nothing for acquisition or retention. If you hate sales calls, this will frustrate you.

---

## 3. Automated Social Media Content Repurposing

I take one long-form piece of content per week (a blog post or a recorded video), run it through a pipeline that extracts key quotes, generates 5–8 short social posts in different formats (thread hooks, quote cards, listicle snippets), and schedules them across Twitter, LinkedIn, and a newsletter.

**Stack:**

- OpenAI API for text extraction and rewriting (roughly $2–3 per long-form piece)
- Canva API for generating quote card images
- Buffer API for scheduling across platforms
- A Notion database as the editorial queue — I review everything before it publishes
- Zapier to connect the pieces together

**What it earns:** This one is indirect. It grew my email list from roughly 800 to 4,300 subscribers over 14 months. The list monetizes through sponsorships ($150–$300 per send once you cross 3,000 subscribers) and by driving traffic back to the price-monitoring site above.

**The limitation:** AI-generated social posts tend to sound flat after a while. Followers notice. I still manually rewrite about 40% of what the pipeline produces. If I publish everything untouched, engagement drops by roughly half. The automation saves me drafting time, but it does not save me editing time — and the editing is where the quality lives.

---

## What I Would Tell Someone Starting Today

Do not build the biggest system first. Build the smallest version of one of these that can generate a single dollar. The price monitor with one affiliate link. The PDF report for one friend's business. The social pipeline for one blog post.

Each of these took me multiple months to get right, and I broke at least two of them repeatedly before they stabilized. The honest math: none of these replaced a full-time income, but combined they cover my rent. That took four years.

If you need income in 30 days, sell a service you perform manually and automate it later. If you can wait 6–12 months and want something that compounds, any of these three will get there — provided you keep feeding them attention.
