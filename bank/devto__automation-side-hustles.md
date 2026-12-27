# Automation side hustles

# How I Built a Passive Income Stream With No-Code Automation (And The One Catch)

I used to think "automation" meant writing complex Python scripts or hiring a developer to build a custom dashboard. It wasn’t until I started treating automation as a *product* rather than a *process* that things clicked.

Here is exactly how I set up an automated side hustle that runs while I sleep, the specific tools I use, and the one annoying limitation that keeps me from scaling it to millions.

## The Idea: Automated Lead Generation for Local Businesses

The core concept is simple: find local businesses that are missing basic digital infrastructure (like a simple booking link or a missing Google Business Profile optimization) and automate the outreach.

I didn’t build a SaaS. I built a *service* that feels like a product.

## The Stack (And Why I Chose These Tools)

I use three main tools. No code required.

1.  **Zapier (or Make.com):** For connecting apps. I use Make because it’s cheaper for high-volume workflows and has a more visual interface for debugging.
2.  **Apify (or ScrapingBee):** To pull public data. Specifically, I scrape Google Maps for businesses in a specific niche (e.g., "dentists in Austin, TX") that have fewer than 50 reviews.
3.  **Mailchimp (or SendGrid):** For sending the personalized email.

### Step 1: The Data Pull

Every Monday, my Make.com scenario triggers. It sends a request to Apify to scrape the latest Google Maps data for "dentists" in my target city. The output is a clean CSV file with:
*   Business Name
*   Email Address (if available)
*   Phone Number
*   Number of Reviews
*   Website URL

**Concrete Detail:** I set the filter to only pull businesses with *between 10 and 50 reviews*. Why? Businesses with <10 reviews are often new and might not have a budget. Businesses with >50 reviews are usually happy with their current setup. The 10–50 range is the "sweet spot" for upselling.

### Step 2: The Personalization Engine

Raw data is cold. I use a simple AI prompt (via OpenAI’s API, connected in Make) to generate a *short* personalized opening line for each email.

**The Prompt:**
> "Write a 1-sentence compliment about [Business Name] based on their [Number] reviews. Keep it under 15 words."

**Example Output:**
> "Your recent 5-star reviews for patient care are impressive."

This takes the email from "spam" to "human."

### Step 3: The Delivery

The email is sent via SendGrid. The subject line is: "Quick question about your Google profile."

The body is:
> Hi [Name],
>
> [Personalized Compliment]
>
> I noticed your Google Business Profile is missing [specific missing element, e.g., "recent photos" or "a booking link"].
>
> I help local businesses fix this in under 24 hours for $99.
>
> Interested?
>
> Best,
> [My Name]

## The Result

In the first month, I sent 200 emails.
*   **Open Rate:** 42% (much higher than the industry average of 20%).
*   **Reply Rate:** 8%.
*   **Conversion:** 3 clients at $99 each = $297.

It’s not millions. But it’s $297 for less than 1 hour of work (setting up the automation).

## The One Honest Limitation

Here’s the catch: **You can’t fully automate the *close*.**

The automation handles the *outreach*. But if someone replies, "Sure, send me more info," you still have to manually reply. If you try to automate the *entire* conversation with an AI chatbot, it sounds robotic and loses the human touch that closes sales.

So, my "side hustle" is actually **half-automated**. I spend 10 minutes a day replying to leads. The automation handles the heavy lifting of finding and contacting them, but I still need to be present to close the deal.

## Why This Works as an Evergreen Side Hustle

1.  **It’s Scalable:** You can add more cities or niches (e.g., "plumbers in Dallas") with one click.
2.  **It’s Low Risk:** You’re not building a product. You’re selling a service. No inventory, no customer support for a broken app.
3.  **It’s Timeless:** Businesses will always need visibility. Google Maps is not going away.

## How to Start

1.  Sign up for **Make.com** (free tier is enough to start).
2.  Sign up for **Apify** (pay-per-use, so you only pay for what you scrape).
3.  Create a simple **SendGrid** account.
4.  Build the workflow: Scrape → Filter → Personalize → Send.
5.  Test it on 10 businesses. If they reply, you have a business.

## Final Thought

Automation isn’t about replacing humans. It’s about removing the *boring* parts of human work so you can focus on the *valuable* parts. In this case, the boring part is finding emails. The valuable part is closing the sale.

Start small. Test one niche. Scale later.
