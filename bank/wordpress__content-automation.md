# Content automation

# How I Automated 80% of My Content Pipeline (And What I Still Do by Hand)

I run six niche sites and publish roughly fourteen posts a week. At one point I was writing every post by hand, and it consumed about twenty-five hours weekly. After rebuilding the workflow around automation, that dropped to about six hours, almost all of it review and editing rather than drafting.

Here is the exact pipeline, the tools, the numbers, and the one part I refuse to automate.

## The stack

- **Idea capture:** Airtable base with columns for keyword, search intent, target site, and priority score (1-5).
- **Brief generation:** A Make scenario calls the OpenAI API with a template prompt that outputs title, outline, target word count (usually 1,200-1,800 words), and three internal-link suggestions.
- **Drafting:** A second API call writes the draft from the brief. I use a system prompt that fixes voice, bans filler phrases, and requires one concrete example per section.
- **Human pass:** I spend roughly four minutes per draft checking facts, tightening openings, and adding a personal anecdote. This is the 20% I keep.
- **
