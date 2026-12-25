# AI tools for passive income

# Building a Hands-Off Content Pipeline With AI Tools

I run a small network of niche informational sites that earn money through display ads and digital product sales. The entire operation runs on a loop I built once and check once every couple of weeks. Here is how the system works, what tools I use, and where it breaks down.

## The Core Idea

The goal is not to replace writing. It is to remove the manual labor of moving words from a document to a live page that earns money. I use AI to draft the content, an automation platform to move it, and a simple storefront to collect payment. Once the pipeline is built, adding a new product is mostly a matter of feeding it a topic and clicking one button.

## Tools in the Stack

- **OpenAI API** for drafting articles and rewriting meta descriptions
- **Airtable** as the content database and queue
- **Make.com** for the automation logic between Airtable, the AI, and the website
- **WordPress** as the publishing endpoint
- **Gumroad** for delivering paid PDFs and email capture

I chose these because they have stable APIs and do not require maintaining my own server infrastructure.

## The Workflow Step by Step

### 1. Maintain a topic queue in Airtable

I keep a base with four columns: Topic, Keyword, Draft, and Status. When I want a new article, I add a row with a keyword like "how to clean a mechanical keyboard" and set the status to "Pending." I never write the first draft in a word processor anymore. The base is the single source of truth.

### 2. Generate the draft with a prompt template

My prompt looks like this:

```
Write a 700-word beginner-friendly article about {{Keyword}}.
Use H2 headings for each major step.
Include a short introduction, three to five actionable steps, and a conclusion.
Do not include a date or any reference to current events.
Tone: practical and direct.
```

I run this through the OpenAI API and paste the result into the Draft column. The output usually needs light editing for factual accuracy, especially around product names or version numbers, but it saves me from staring at a blank page.

### 3. Automate the hand-off to WordPress

In Make.com, I built a scenario that watches the Airtable base. When a record changes to "Ready," the scenario:

1. Pulls the Draft and Topic fields
2. Sends the draft to the OpenAI API again for a meta title and meta description under 60 and 160 characters respectively
3. Creates a new WordPress post via the REST API with the title, body, meta fields, and a featured image pulled from a free stock photo API
4. Updates the Airtable record to "Published" and stores the post URL

The whole transfer takes about thirty seconds. I do not copy-paste between tools.

### 4. Bundle and monetize

Every four to six articles on a related topic, I use AI to combine them into a short PDF guide. I upload the PDF to Gumroad, set a price between $5 and $12, and embed the product link inside the related WordPress articles. The articles bring in ad impressions; the PDFs bring in direct sales. Both continue earning without new work after publication.

### 5. Refresh on a schedule

I set a reminder to review the top ten pages by traffic once per quarter. If a tool I referenced changed its interface, I update the screenshot and the step. AI helps me rewrite the outdated sections quickly, but I do not automate the review because factual drift is where these sites lose credibility.

## Realistic Numbers

A single article in this pipeline costs roughly $0.04 to $0.12 in API tokens, depending on length. Building the Make
