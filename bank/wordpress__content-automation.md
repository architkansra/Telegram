# Content automation

# How I Run a Content Pipeline Without Writing Every Post

I built my first content automation pipeline because I was spending six hours every weekend writing blog posts that performed no better than the ones I scheduled in twenty minutes. The goal was never to remove my judgment from the process. It was to remove the blank page.

Here is the system I use, the tools involved, and where it still falls short.

## The stack I actually use

- **Airtable:** My content database. Each record holds a topic, target keyword, status, draft text, and final URL.
- **Make.com:** The glue. It watches Airtable for status changes and moves data between apps.
- **OpenAI API:** Generates the first draft from a structured prompt.
- **WordPress REST API:** Publishes the draft directly to my site as a pending post.
- **Unsplash API:** Pulls a free featured image based on the article topic.
- **Grammarly:** Catches the obvious grammar and tone issues before publication.

## The workflow, step by step

1. **Capture the idea.** I add a row to Airtable with the topic, target keyword, and a one-sentence angle. I set the status to "Draft."
2. **Generate the outline.** Make.com triggers when the status changes to "Outline." It sends the keyword and angle to the LLM API with a prompt that requests an H1, five H2 sections, and a word count target of 800 words.
3. **Write the draft.** A second scenario pulls the approved outline and asks the API to write the full article. I instruct it to avoid fluff introductions and to include one concrete example per section.
4. **Add the image.** Make.com queries the Unsplash API using the target keyword and attaches the result to the Airtable record.
5. **Publish to WordPress.** The scenario sends the title, body, featured image URL, and category to the WordPress REST API. The post lands in my site as "Pending Review."
6. **Human review.** I open the pending post, read it aloud, cut anything that sounds generic, add internal links to older articles, and hit schedule.

The whole pipeline runs on about ninety minutes of maintenance per week. Most of that time is spent in step six.

## What the numbers look like

I publish four posts per week through this system. The API cost averages twelve cents per article. Before automation, I was paying a freelance writer seventy-five dollars per post. My current cost per published piece is under twenty cents, not counting my own editing time.

Traffic from automated posts matches my hand-written posts within a three-month window. The difference is volume: I can maintain a steady publishing schedule without burning out.

## The honest limitation

The system cannot do original reporting. It summarizes what already exists online, which means my automated posts risk sounding like every other article in the niche if I do not add a personal case study, a screenshot from my own dashboard, or a contrarian take in the introduction. I spend roughly twenty minutes per post injecting that original element. Without it, the content ranks poorly and readers bounce.

## Why I keep it running

Automation does not replace my voice. It handles the first draft so I can spend my time on editing, linking, and strategy instead of staring at a blinking cursor. If you are publishing more than two pieces of content a week, the setup pays for itself quickly.
