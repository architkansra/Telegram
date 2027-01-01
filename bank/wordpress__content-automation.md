# Content automation

# How I Automate Content Publishing Without Losing Quality

I used to spend six hours every week formatting posts, finding images, and scheduling them before publication. That changed when I built a content automation system that moves a topic from idea to WordPress draft in under ten minutes. I still write the final edits, but the mechanical work is gone.

Here is the exact stack I use and how it fits together.

## The tools in my stack

- **Airtable**: My content calendar and brief database. Each record holds a topic, target keyword, word count goal, and status.
- **Make**: The automation platform that watches Airtable and moves data between apps. I pay $29 per month for the core plan.
- **OpenAI API**: Generates outlines and first drafts based on my prompts. I budget roughly $0.02 per 1,000 tokens.
- **WordPress REST API**: Receives the finished draft and creates a post directly in my WordPress admin as "Pending Review."

## The workflow, step by step

**Step 1: Log the brief**  
I create a new record in Airtable with the topic, primary keyword, desired length (usually 1,200 words), and a one-sentence angle. I set the status to "Ready."

**Step 2: Trigger the scenario**  
Make monitors that Airtable view. When a record hits "Ready," it pulls the brief data and sends it to the OpenAI API with a prompt I wrote once and saved as a template. The prompt asks for an H1, five H2 sections, and an 800- to 1,200-word draft in a conversational practitioner voice.

**Step 3: Generate the draft**  
The API returns the text. Make parses the response, strips markdown formatting that WordPress doesn't need, and packages the title and body into a REST API call.

**Step 4: Publish to WordPress as a draft**  
Make sends a POST request to my WordPress `/wp-json/wp/v2/posts` endpoint using an application password. The post lands in WordPress with the status set to "Draft," not "Publish."

**Step 5: My human review**  
I open the WordPress editor, read the draft, add original examples, fix any factual slips, insert my own images, and hit Publish. The whole review usually takes 20 to 30 minutes.

## The honest limitation

The automation cannot verify facts or contribute lived experience. It writes plausible-sounding sentences that may be wrong, so I treat every output as a rough draft that requires fact-checking and personal storytelling before it goes live. If I skip that step, the content reads generic and erodes trust.

## Why this works long-term

The system separates production from judgment. Make handles the copy-paste, formatting, and API plumbing. I handle the voice, accuracy, and final decision. Because none of the steps rely on a specific date, platform trend, or news cycle, the same setup runs whether I publish one post a month or twelve.
