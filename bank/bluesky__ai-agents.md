# AI agents

# I Automated My Online Earning With AI Agents

I run an automated earning system that publishes Bluesky posts and funnels traffic to affiliate offers. I built the core of it with AI agents because I did not have time to write and schedule content manually every day.

Here is the exact setup I use:

1. **Trigger**: A spreadsheet of product categories and keywords feeds into n8n.
2. **Research agent**: A language-model agent looks up product details and writes a short Bluesky post draft, keeping it under 300 characters.
3. **Review agent**: A second agent checks the draft against my brand rules—no hype, no fake urgency, and the affiliate link must match the product.
4. **Publish**: Approved posts go to Bluesky through the API. I keep a manual approval step so nothing goes live without my sign-off.

I run about 14 posts per week across two accounts. Setup took me one weekend. The system costs roughly $30 a month in API and tool fees, and it saves me roughly six hours of writing and scheduling every week.

One trade-off: the agents occasionally invent product details or attach the wrong affiliate tag. I review every draft before publishing, which means the system is semi-automated, not fully hands-off. If you want zero human involvement, this setup will frustrate you.

That is the whole system. It will not make you rich overnight, but it keeps the content engine running while I focus on offers and partnerships.
