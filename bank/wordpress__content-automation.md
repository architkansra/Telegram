# Content automation

# My Content Automation System: From Idea to Published Post

I write every article from a blank document. That used to mean staring at a cursor for thirty minutes before typing a single sentence. Now my blank document is filled by a scenario I built once, and I spend my time editing instead of originating.

Here is the exact setup I run.

## The stack

- **Airtable:** one base with a table called `Content Pipeline`. Fields include `Topic`, `Keyword`, `Status`, `Outline`, `Draft`, `WordPress ID`, and `Publish Date`.
- **Make:** the automation platform that watches the Airtable base and moves records between steps.
- **OpenAI API:** generates outlines and first drafts using prompts I saved in a Make scenario.
- **WordPress REST API:** receives the final draft and creates the post.
- **Slack:** sends me a notification when a draft is ready for review.

I target four posts per week. Each automated draft costs roughly $0.30 to $0.60 in API tokens. My total hands-on time per published post is about fifteen minutes.

## The workflow, step by step

**Step 1: Capture the idea.**  
When I find a topic worth covering—usually from customer questions, search data, or a gap in a competitor’s archive—I create a record in Airtable. I enter the working title, the primary keyword, and set the status to `Idea`.

**Step 2: Queue for automation.**  
When I change the status to `Ready`, Make triggers. The scenario reads the record, pulls the keyword, and sends a request to the OpenAI API with a saved outline prompt. The prompt asks for an H1, five H2 sections, and a suggested word count between 900 and 1,200 words.

**Step 3: Draft generation.**  
Make takes the outline response and sends a second request to the API for the full draft. I instruct the model to write in a direct, first-person voice, avoid filler introductions, and include one concrete example per section. The draft lands back in the Airtable record under the `Draft` field.

**Step 4: Human review.**  
Make posts a message to a private Slack channel with a link to the Airtable record. I open the draft, read it aloud, and make three specific changes every time:

1. I replace the generic opening with a sentence about a real situation I encountered.
2. I add at least one specific number or tool name that the model would not know.
3. I check the H2s for logical order and delete any section that repeats another.

**Step 5: Publish.**  
After editing, I copy the final text into WordPress through the REST API module in Make. I set the category, add a featured image manually, and schedule the post. The Airtable status flips to `Published`, and the WordPress post ID is written back to the record so I can find it later if I need to update it.

## One honest limitation

Automation handles structure, tone consistency, and volume, but it cannot do original reporting. If I publish the raw output without my edit, the post reads correctly but lacks a reason for a reader to trust it over any other page on the same topic. The trade-off is that I save production time, but I must still spend editorial time on every piece. I do not automate the final publish button without reading the draft first.

## What this protects

The goal of this system is not to remove me from the process. It is to remove the blank document. I still decide what is worth writing, what the argument should be, and whether the piece is ready for an audience. The automation only carries the words from my notes to the site.
