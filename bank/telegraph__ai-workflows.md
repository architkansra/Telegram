# AI workflows

# Building an AI Workflow That Earns While I Sleep

I run a small portfolio of niche websites. For years, I wrote every article by hand, posted it manually, and watched traffic trickle in. I replaced that manual loop with an AI workflow that now publishes three articles a week across two sites without me touching the keyboard after the initial setup.

Here is the exact stack I use:

- Make.com (scenario automation)
- OpenAI GPT-4 (drafting)
- Perplexity API (fact-checking and sourcing)
- Airtable (content calendar and queue)
- WordPress API (publishing)

Step 1: Idea queue. I keep a running list of keywords in Airtable. Each row has a target keyword, a search volume estimate, and a status field. I spend about 30 minutes on Sunday adding 10 to 15 ideas.

Step 2: Research. Make.com watches the Airtable base. When a row moves to "Ready," it sends the keyword to Perplexity. Perplexity returns facts, stats, and source URLs. I do not let the AI invent sources; I pull real URLs and paste them into the brief.

Step 3: Drafting. The brief goes to OpenAI with a strict prompt: write 1,200 words, H2 structure, include the keyword in the first paragraph, no fluff intros. I get a draft in about 90 seconds.

Step 4: Human edit. I read every draft. I cut the robotic transitions, add one personal example, and insert an affiliate link where it fits naturally. This takes 12 to 15 minutes per article.

Step 5: Publish. Make.com pushes the final text to WordPress via API, sets the category, and schedules it for Tuesday and Thursday at 8:00 a.m.

Numbers: The whole pipeline costs me roughly $60 a month in tool subscriptions and API usage. It produces six articles a month. At my old freelance rate, that would be $900 to $1,200 in writing fees. My sites earn between $800 and $1,400 a month from display ads and affiliate commissions, so the workflow pays for itself many times over.

The honest limitation: the first draft always sounds generic until I edit it. If I skip the human pass, bounce rates go up and affiliate clicks drop. The AI handles volume; I still handle voice.
