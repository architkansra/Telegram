# AI tools for passive income

# Building an AI-Assisted Niche Site for Passive Income

I run a small content site in the home-organization niche that earns money through affiliate links and a $29 digital guide. The content is drafted by AI, edited by me, and published on a schedule that requires about four hours of maintenance per week. It is not fully passive—nothing is—but it is the closest thing I have built to a system that runs while I sleep.

## The Stack I Use

I chose tools I already understood so I would not spend weeks learning new infrastructure.

- **Next.js** with Tailwind CSS for the frontend
- **Vercel** for hosting and edge functions
- **Supabase** for the PostgreSQL database and user authentication
- **OpenAI API** (GPT-4o) for article drafting
- **Make.com** for workflow automation between the CMS and email platform
- **ConvertKit** for the newsletter and paid-product delivery
- **Stripe** for checkout on the digital guide
- **Cloudflare** for DNS and caching

Total monthly tooling cost sits around $45, not including my time.

## How the Content Pipeline Works

I do not let AI publish unsupervised. My workflow looks like this:

1. **Topic selection.** I maintain a spreadsheet of 120 keyword clusters in the home-organization niche. I pick clusters with informational intent and commercial affiliate potential, such as "closet organization systems" or "pantry storage containers."
2. **Outline generation.** I feed the keyword into a prompt I wrote that asks for an H1, H2s, a target word count of 1,200 to 1,500 words, and three internal linking opportunities to existing articles.
3. **Drafting.** I call the OpenAI API from a small Node.js script. The script inserts the outline, requests section-by-section output, and saves the raw Markdown to Supabase.
4. **Human editing.** I read every draft, rewrite the introduction, add at least two original photos I took myself, insert affiliate links, and verify product prices. This usually takes 20 to 30 minutes per article.
5. **Publishing.** A Make.com scenario watches Supabase for rows marked "ready," pushes the Markdown to my Next.js CMS, triggers a build on Vercel, and adds the subscriber to a ConvertKit sequence.

I publish two articles per week. At roughly $0.015 per 1,000 tokens, my API spend for content generation is under $40 per month.

## Monetization Setup

The site has two revenue streams:

**Affiliate links.** Each article contains three to five affiliate links to home-organization products. I use Amazon Associates and two niche affiliate programs for storage furniture. Commission rates vary from 3% to 8% depending on the category.

**Digital guide.** I wrote a 42-page PDF titled *The Small-Space Organization System*. It sells for $29. I promote it through a popup on high-traffic articles and through a five-email welcome sequence for new newsletter subscribers.

## Concrete Numbers

Over the last twelve months, the site averaged roughly 45,000 visitors per month. Newsletter signups convert at about 1.8% of traffic. Of those subscribers, roughly 2.5% purchase the $29 guide within the first 90 days. Affiliate revenue averages about $520 per month, and the digital guide adds another $600 to $900 per month. Combined, the site produces between $1,100 and $1,400 monthly before taxes.

My time investment is approximately 16 hours per month: eight hours editing, four hours on SEO maintenance, and four hours answering support emails
