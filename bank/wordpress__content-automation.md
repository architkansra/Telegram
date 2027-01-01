# Content automation

# How I Automate Content Publishing Without Losing Quality

I publish between 12 and 18 pieces of content a month across three niche sites while spending roughly four hours a week in my dashboard. The rest happens through a pipeline I built once and rarely touch. This is not a set-it-and-forget-it money machine. It is a repeatable production line that moves a topic from keyword to published post with as little manual typing as possible.

## The stack I use

I keep the tool count low so the system does not break when one service changes its API.

- **Airtable**: My content database. Each record holds a target keyword, proposed title, target word count, status, and final URL.
- **Make.com**: The automation layer that watches Airtable and moves data between apps.
- **OpenAI API**: Generates outlines and first drafts based on strict prompts I control. I do not use it to publish unedited output.
- **WordPress REST API**: Receives the finished draft and creates a post in draft status.
- **Hemingway Editor**: My quick readability check before anything goes live.

Monthly tool costs run between $60 and $90, depending on API usage and Airtable record volume.

## The workflow, step by step

**Step 1: Queue the topic**
I add a row to Airtable with a seed keyword, a target word count (usually 1,200 to 1,800 words), and set the status to "Queued." I never let the automation pick keywords on its own. Keyword selection still requires human judgment about search intent and commercial value.

**Step 2: Generate the outline**
A Make scenario watches for "Queued" records. When it finds one, it sends the keyword and word count to the OpenAI API with a prompt that demands an H1, five to seven H2 headings, and a short note under each heading explaining what to cover. The outline returns to Airtable, and I mark the record "Outline Ready."

**Step 3: Draft the article**
The same scenario sends the approved outline back to the API with instructions to write the full draft. I set temperature to 0.7 and ask for plain, active language. The draft lands in an Airtable long-text field.

**Step 4: Human edit**
This is the non-negotiable step. I open the draft, rewrite the introduction, replace generic examples with specific ones from my own experience, and cut any repetitive transitions. I spend 15 to 20 minutes per article here. Without this pass, the content reads like every other automated post on the internet.

**Step 5: Publish to WordPress**
Once I change the Airtable status to "Approved," Make pushes the title, body, meta description, and featured image URL to WordPress via the REST API. The post is created as a draft. I log into WordPress, set the category and tags, and hit publish or schedule.

**Step 6: Log the result**
I record the publication date and target keyword in the same Airtable row so I can track which topics actually earn traffic later.

## What the numbers look like

Over a typical month, I produce 12 to 18 articles. Writing them from scratch would take me 20 to 30 hours. With the pipeline, my active time is about four hours per week, mostly editing and quality control. The cost per article, including tools and API calls, comes out to roughly $4 to $6.

I do not claim this replaces a full-time writer. It replaces the blank-page problem and the mechanical work of formatting and uploading.

## The honest limitation

Automation handles structure and first drafts well, but it cannot produce original experience. If I rely on it too heavily, the content becomes technically correct but emotionally flat, and readers
