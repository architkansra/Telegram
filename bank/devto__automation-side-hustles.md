# Automation side hustles

# How I Built a Passive Income Stream With No-Code Automation (And The One Catch)

I used to think "passive income" meant writing a book and waiting for royalties. Then I realized that if I was still actively managing the process, it wasn’t passive—it was just a job with better hours.

About two years ago, I started building automated side hustles using no-code tools. The goal was simple: create a system that generates value while I sleep. I didn’t want to trade hours for dollars. I wanted to trade logic for dollars.

Here is exactly how I built my primary automation income stream, the specific tools I use, and the one honest limitation that keeps me from scaling it to millions.

## The Core Idea: Automated Lead Generation for Local Businesses

The most reliable automation side hustle I found wasn’t selling a digital product. It was selling **qualified leads** to local service businesses (plumbers, roofers, dentists) using automated web scraping and email outreach.

Most local businesses have terrible digital presence. They don’t have time to scrape Google Maps for potential clients or send personalized emails. I built a system that does this for them, automatically.

## The Tech Stack (And Why I Chose These)

I don’t write code. I use visual builders. Here is the exact stack:

1.  **Make (formerly Integromat):** This is the brain. It connects different apps. I use it to orchestrate the flow.
2.  **Apify:** For scraping. I use Apify’s Google Maps scraper to extract business names, emails, and phone numbers from specific niches in specific cities.
3.  **Gmail (via SMTP):** To send the outreach emails.
4.  **Notion:** To store the leads and track which ones responded.

## Step-by-Step: Building the System

### Step 1: Define Your Niche and Location
Don’t try to automate for "all businesses." Pick one niche. I started with **roofers in Austin, Texas**. Why? High ticket value, recurring need, and many older business owners who aren’t tech-savvy.

### Step 2: Scrape the Data
I set up an Apify actor to scrape Google Maps for "roofer near me" in Austin. It extracts:
*   Business Name
*   Website URL
*   Email Address (if available)
*   Phone Number

I run this scrape once a week. The data is exported to a CSV file.

### Step 3: Clean and Enrich the Data
The scraped data is messy. I use Make to:
1.  Read the CSV.
2.  Filter out businesses with no email.
3.  Check if the website is live (using a simple HTTP request).
4.  Remove duplicates.

This leaves me with a clean list of 50–100 qualified leads per week.

### Step 4: Automate the Outreach
This is where the magic happens. I don’t just send a generic "Hi, I can help you" email. I send a personalized value proposition.

I use Make to:
1.  Take each lead’s name and business name.
2.  Generate a short, personalized email using a template.
3.  Send it via Gmail.

**The Email Template:**
> Hi [Name],
>
> I noticed your roofing business in Austin. I help roofers get more qualified leads from Google Maps.
>
> I’ve already identified 5 potential customers in your area who are searching for roofers right now. Would you like me to send you their contact info?
>
> Best,
> [My Name]

### Step 5: Follow-Up Automation
If they don’t reply, Make automatically sends a follow-up email 3 days later. If they reply "Yes," the lead is marked as "Hot" in Notion, and I get a notification on my phone.

## The Honest Limitation: The "Trust Gap"

Here is the one catch that prevents this from being truly passive at scale.

**You still have to close the deal.**

The automation gets you the lead. But if the local business owner doesn’t trust you, they won’t pay you. I’ve found that I need to spend about 5–10 hours a week on phone calls and Zoom meetings to close the first few clients.

Once they are on board, the automation runs itself. But if you want to scale to 100 clients, you need to be available to handle the initial trust-building. This isn’t fully passive; it’s "semi-passive." You’re automating the tedious work, but you’re still the face of the business.

## Why This Works Better Than Dropshipping

Dropshipping requires you to handle customer service, returns, and ad spend. Automation side hustles like this have:
*   **Low overhead:** Make and Apify cost less than $50/month.
*   **No inventory:** You’re selling information.
*   **Recurring revenue:** You charge a monthly fee for ongoing lead generation.

## Getting Started

1.  Sign up for **Make** (free tier is enough to start).
2.  Create an **Apify** account (free credits available).
3.  Pick one niche and one city.
4.  Build the scraper.
5.  Send 10 emails manually to test the response rate.
6.  Automate it.

The key is to start small. Don’t try to automate the whole world. Automate one niche, one city, and one process. Once that works, you can replicate it.

I’ve been doing this for two years. It’s not a get-rich-quick scheme. It’s a get-rich-consistently scheme. And the best part? I can run it from my laptop while drinking coffee.
