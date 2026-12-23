# Content automation

# The Content Automation Workflow I Finally Stopped Rebuilding

I publish a lot of posts, and for a long stretch I did every step by hand: write, format, upload images, set metadata, schedule. It ate the whole afternoon. I kept rebuilding half-broken scripts, so I settled on one pipeline that has held up. Here is the exact setup, including the part that broke and the trade-off I accepted.

## What I automated

Draft generation, image placement, metadata, and publishing. Not editing. Editing stays human. That boundary matters more than any tool choice.

## The stack

- Airtable as the editorial calendar (title, outline, keyword, status, publish date column)
- Make for orchestration
- OpenAI API for the draft
- WordPress REST API for publishing
- AWS S3 for images

## The flow

1. A new Airtable row with status "Ready to draft" triggers a Make scenario.
2. Make sends title, outline, and keyword to OpenAI using one fixed prompt template. Returns markdown.
3. A small Python cleanup step strips fluff, normalizes headings, and inserts image placeholders.
4. Make picks a featured image from an S3 folder keyed to the category slug, uploads it to the WordPress media library through the REST API, and captures the attachment ID.
5. Make creates the WordPress post as a draft: content, title, excerpt, featured media, categories, tags.
6. Status updates to "Needs review."
7. I review and edit. When
