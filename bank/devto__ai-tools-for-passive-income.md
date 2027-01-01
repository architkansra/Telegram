# AI tools for passive income

# Building an AI-Powered Content Pipeline for Passive Income

I run a small technical content site that earns passive income through affiliate links and paid subscriptions. The site publishes short programming tutorials and tool comparisons. I do not write every article by hand. Instead, I built a pipeline that uses AI to draft the content, automation to publish it, and payment processing to collect revenue. The system took me about 40 hours to assemble. It now earns roughly $800 to $1,200 per month with about two hours of weekly maintenance.

Here is the stack I use and the exact steps I followed.

## The tools

- **OpenAI API**: generates article drafts, headlines, and meta descriptions from structured prompts.
- **Make.com**: connects Airtable, the AI API, and my publishing platform without custom backend code.
- **Airtable**: stores the content calendar, approved topics, draft status, and published URLs.
- **Ghost**: self-publishing platform with built-in membership and subscription features.
- **Stripe**: processes paid subscriptions through Ghost’s native integration.
- **Amazon Associates**: affiliate program for books, courses, and developer tools mentioned in articles.

I chose these tools because they expose APIs or native integrations, which means I can move data between them without writing a custom application from scratch.

## The workflow

### Step 1: Maintain an evergreen topic list

In Airtable, I keep a table with four columns: topic, status, target keyword, and published URL. I only add topics that do not depend on a specific software version or news cycle. Examples include "how to use SQL window functions," "debugging Python exceptions," and "comparing static site generators for personal blogs." I avoid anything tied to a specific release date or framework version because those articles decay quickly.

### Step 2: Generate drafts with AI

When a topic moves to "ready to write," Make.com triggers an OpenAI API call. My prompt looks like this:

```
Write an 800-word technical tutorial about {{topic}}.
Target audience: beginner to intermediate developers.
Include: a short introduction, three code examples, a common pitfalls section, and a conclusion.
Tone: practical and direct. Avoid hype.
Keyword to include naturally: {{target keyword}}
```

The API returns a draft in Markdown. I paste it into a Google Doc for a quick human pass. I check that code examples run, links are accurate, and the tone matches my site. This edit usually takes 15 to 20 minutes per article.

### Step 3: Publish automatically

Once the draft is marked "approved" in Airtable, Make.com sends the Markdown to Ghost via its API. Ghost creates the post, sets the publication date, and applies the correct tags. The automation also generates a meta description using a second AI prompt so each page has search-friendly metadata without manual input.

### Step 4: Insert monetization

Every published article includes two affiliate links placed contextually—one for a relevant developer book or course, and one for a hosting or IDE product I actually use. I also run a paid newsletter tier through Ghost. Free readers get one article per week; paid subscribers receive a deeper dive and downloadable code samples. Stripe handles the recurring billing automatically.

### Step 5: Measure and prune

I review analytics once a month. Articles that earn less than $5 in affiliate revenue over 90 days and receive under 100 page views get rewritten or removed. This keeps the site focused on content that actually generates passive income rather than content that only looks busy.

## Honest limitation

The biggest trade-off is upfront maintenance. The automation breaks when an API changes, when Ghost updates its webhook format, or when an affiliate program alters its commission structure. I spend roughly two hours per month fixing broken connections and updating prompts
