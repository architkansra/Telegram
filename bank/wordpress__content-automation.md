# Content automation

# How I Automate Content Production Without Losing Quality

I used to spend six hours writing and formatting blog posts. Now I spend forty-five minutes reviewing drafts and hitting publish. The difference is a content automation pipeline I built two years ago and have run continuously since.

Here is the exact system I use, the tools involved, and where it still requires human judgment.

## The Database Layer

Everything starts in Airtable. I maintain a base with four columns:

1. **Topic** — a one-sentence article idea
2. **Target keyword** — the primary search phrase
3. **Status** — a single-select field with options: Idea, Ready, In Review, Published
4. **Draft** — a long-text field where the automation drops the machine-generated article

When I change a record’s status to Ready, the automation triggers. I typically queue ten to fifteen articles at a time.

## The Automation Workflow

I use Make.com to orchestrate the pipeline. The scenario runs on this sequence:

1. **Watch Airtable** — triggers when a record moves to Ready status.
2. **Generate draft** — sends the topic and keyword to the OpenAI API with a prompt that requests an 800-word article, H2 subheadings, and a concluding summary. I set temperature to 0.7 and max tokens to 1,600.
3. **Fetch image** — queries the Unsplash API for a photo matching the target keyword and downloads the URL.
4. **Create WordPress post** — uses the WordPress REST API to create a new post as a draft, assigns it to the correct category, sets the featured image from Unsplash, and populates the post content with the AI draft.
5. **Notify me** — sends a Slack message with the WordPress edit URL so I can review it.

The entire technical setup took one weekend. Monthly tool costs run about $89 across Airtable, Make, and API usage.

## My Review Step

The automation writes the first draft. I do not publish it untouched.

When the Slack notification arrives, I open the WordPress editor and spend ten to fifteen minutes on each post:

- Rewrite the introduction to match my voice
- Add two or three internal links to older articles on the site
- Verify any statistics or product claims
- Replace generic AI transitions with tighter phrasing
- Set the publish date or schedule it

After review, I change the Airtable status to Published. The whole batch of ten articles usually takes me about two hours from notification to schedule.

## Honest Limitation

Automation handles volume and structure, but it does not handle original insight. The AI drafts are grammatically correct and topically relevant, yet they consistently lack personal anecdotes, specific case studies, and nuanced opinion. If I publish without editing, the content reads like generic web filler. The trade-off is that I save roughly twelve hours of production time per month, but I must still invest editorial time in every piece, or the site loses its distinct voice.

## What This Looks Like at Scale

I run this pipeline for three niche sites. Combined, they publish thirty articles per month. Without automation, that output would require a part-time writer or my full attention for several days each month. With it, I manage the editorial calendar in an afternoon and spend the rest of my time on promotion and product work.

If you are considering a similar setup, start with one site and five articles. Map the manual steps you repeat every time, then automate them one at a time. The tools change, but the principle stays the same: let the machine handle the repeatable production work, and reserve your time for the judgment that machines cannot provide.
