# AI earning systems

# I Built an AI Earning System That Runs on a Weekly Schedule

I run a small portfolio of niche websites that generate most of their revenue through affiliate links and digital product sales. The content is produced by an AI pipeline I assembled myself, and I spend roughly four hours per week reviewing and publishing what the system generates. The rest happens automatically.

## The Stack

I use five core tools connected through Make.com:

- **OpenAI GPT-4 API** for drafting articles and product comparisons
- **Ahrefs** for keyword research (I target keywords with difficulty under 20 and monthly volume above 1,000)
- **WordPress** as the publishing layer
- **Stripe** for processing digital product sales
- **ConvertKit** for email capture and follow-up sequences

Total monthly tool cost runs between $90 and $120, depending on API usage.

## The Workflow

**Step 1: Keyword queue.** I export a list of 20 low-competition keywords into a Google Sheet every Sunday. The sheet has three columns: keyword, search intent, and target affiliate program.

**Step 2: Automated brief.** Make.com watches that sheet. When a new row is added, it sends the keyword to the OpenAI API with a prompt that outlines a 1,200-word article: introduction, three comparison sections, a buying-guide table, and a conclusion with a product recommendation.

**Step 3: Draft generation.** The API returns markdown-formatted text. I have the system push the draft directly to WordPress as a private post titled with the keyword and the date it was queued.

**Step 4: Human edit.** I open each draft, verify product prices and affiliate links, add one original photograph, and rewrite the introduction if it sounds generic. This takes about 12 minutes per article.

**Step 5: Publish and distribute.** I schedule the post for Tuesday or Thursday morning. ConvertKit automatically sends the new post to my email list, and I share the link in two relevant Reddit communities and one Facebook group.

## The Numbers

I publish eight articles per month. Across three sites, the system currently produces between $800 and $1,500 per month in combined affiliate commissions and digital product sales. The highest-earning article makes roughly $110 per month from a single software affiliate link and has done so for more than a year without updates.

My time investment breaks down to:

- Keyword research: 45 minutes per week
- Editing and publishing: 2 hours per week
- Email and community promotion: 1.5 hours per week

That is roughly 16 hours per month for four figures in revenue, which works out to an effective hourly rate well above what I earned trading time for money before I built this.

## The Honest Limitation

The system is not fully passive. AI drafts frequently hallucinate product features, invent statistics, or miss recent pricing changes, so every article requires human fact-checking before it goes live. If I skip the review step, conversion rates drop by roughly 60 percent because readers spot inaccuracies and leave without clicking. I accept that trade-off because it keeps the content trustworthy, but it means the system cannot run completely unattended.
