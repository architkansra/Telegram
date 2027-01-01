# Content automation

# How I Built a Content Automation System That Runs Without Me

I used to spend my weekends copying drafts from a document into WordPress, setting categories, writing meta descriptions, and clicking publish one post at a time. It was repetitive, and it meant I could only publish as fast as I could manually move text from one box to another.

I built a system that removes that bottleneck. Here is how it works, what it costs, and where it still needs a human.

## The stack I use

I run four tools together. None of them require custom code.

- **Airtable:** A base with one table. Columns include keyword, target word count, tone, status, and final draft.
- **Make:** The automation glue. It watches the Airtable base and moves data between tools.
- **OpenAI API:** Generates the article draft based on a structured prompt.
- **WordPress:** Receives the finished draft through the REST API and creates a post set to "Pending Review."

## The workflow, step by step

1. I add a row to Airtable with a keyword, a word count target (usually 800 to 1,200 words), and a tone note. I set the status to "Ready."
2. Make detects the status change and sends the row data to the OpenAI API with a prompt that asks for H2 headings, a meta description under 160 characters, and no fluff introductions.
3. The API returns the draft. Make pushes it to WordPress as a new post in "Pending Review" status.
4. I log into WordPress, read the draft, make edits, assign a featured image, and publish.

The entire pipeline from Airtable row to WordPress draft takes about ninety seconds.

## Numbers that matter

- Setup time: two weekends.
- Monthly tool cost: roughly $40 across Airtable, Make, and API usage.
- AI cost per post: about four cents.
- Posts I run through the system per month: twelve to sixteen.
- Time I spend editing each automated draft: fifteen to twenty minutes.

## The honest limitation

Automation handles the first draft, but it does not replace judgment. The AI occasionally repeats phrases, misses nuance in the keyword intent, or writes a meta description that reads like a robot. I still read every post before it goes live, and I rewrite the opening paragraph most of the time. If you remove the human edit, the content publishes faster but performs worse.

## What I would do differently if I started over

I would begin with one tool instead of four. I initially tried to automate keyword research, image generation, and social cross-posting at the same time. The system broke constantly. Once I narrowed it to just the writing and publishing loop, it became stable. Add complexity only after the core pipeline runs cleanly for thirty days.

Content automation works best when it is treated like an assembly line: the machine prepares the parts, and a person inspects the finished product before it ships.
