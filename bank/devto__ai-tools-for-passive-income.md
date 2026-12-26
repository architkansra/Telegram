# AI tools for passive income

# How I Built a Small Passive Income Stream with AI Tools (What Actually Worked)

I'm a solo developer who has tried a lot of "passive income" ideas. Most of them were just extra jobs with better marketing. The one system that actually produced recurring revenue without daily babysitting combines three things: a small niche site, AI-assisted content production, and one digital product sold on autopilot. It is not life-changing money, but it pays a real bill every month, and it keeps earning when I am not at the keyboard.

This is a write-up of the exact stack, the workflow, the numbers, and the part I got wrong first.

## The shape of the system

The model is simple:

1. Publish helpful, search-driven articles in a narrow niche.
2. Capture emails with a free lead magnet.
3. Sell one low-priced digital product through an automated email sequence.

AI does not "run" the business. It removes the bottleneck that used to stop me: producing enough decent content and enough product assets to make the funnel real. The work that remains is judgment, editing, and choosing the niche.

## The stack I actually use

- **Keyword research:** Ahrefs for the heavy lifting. When budget is tight, the free tier of Google Keyword Planner plus manual SERP inspection works fine; it just takes longer.
- **Drafting:** Claude for structured outlines and first drafts. ChatGPT for headline variants and FAQ blocks. I never publish a raw draft.
- **Editing and fact-checking:** Me. This is non-negotiable (more on why below).
- **Images:** Midjourney for hero images and simple diagrams. Roughly $10/month on the basic plan.
- **Site:** Astro, deployed on Vercel's free tier. Static, fast, cheap to host.
- **Email:** ConvertKit's free tier up to 1,000 subscribers, then paid.
- **Product delivery:** Gumroad, which takes around 10% plus processing. I accept that cut in exchange for zero fulfillment work.
- **Analytics:** Plausible, self-hosted on a cheap VPS. GA4 is fine too if you prefer free.

Total fixed cost to run the whole thing: about $110/month including Ahrefs. You can cut that to under $20 by dropping Ahrefs and Midjourney.

## The workflow, step by step

### 1. Pick a niche small enough to win

I look for topics with clear search intent, low-to-medium competition, and an audience that already buys digital products. "Best X for Y" listicles in crowded spaces are a trap. I prefer "how to do Z with tool W" queries where the searcher has a specific problem and a budget.

A good test: can I name five products this person would pay $9–$29 for? If not, the niche is too thin.

### 2. Build a content pipeline, not a content sprint

I aim for two articles per week. Each article goes through the same loop:

- Pull the keyword and the top three ranking pages.
- Have Claude produce an outline with the gaps the top pages miss.
- Draft section by section, injecting my own examples, screenshots, and numbers.
- Run a manual pass for accuracy, voice, and anything that sounds like filler.
- Add internal links to older posts and one link to the lead magnet.

The AI saves me roughly 60% of drafting time. It does not save me the thinking.

### 3. Add one lead magnet and one product

The lead magnet is a short checklist or template that solves one slice of the niche problem. The product is a slightly bigger version of the same idea, priced at $19. I sell it through a five-email automated sequence that delivers value first and pitches last.

I deliberately avoided building a course. Courses are support-heavy
