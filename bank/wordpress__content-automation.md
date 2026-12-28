# Content automation

# How I Automate Content Publishing Without Losing Quality

I used to spend four hours writing a single blog post. That schedule killed my other projects, so I built a pipeline that turns a keyword into a published WordPress post with minimal manual input.

## The stack I run

- **Google Sheets**: My content queue. Columns include keyword, target word count, status, and published URL.
- **Make.com**: The automation glue that watches the sheet and moves data between apps.
- **OpenAI API**: Drafts the article based on a prompt I control.
- **WordPress REST API**: Receives the draft and creates a post in my WordPress dashboard.
- **WordPress Application Password**: Lets the automation authenticate without exposing my admin login.

## The workflow, step by step

**Step 1: Queue the topic**  
I add a row to the sheet with a keyword and a target word count. The status column starts as "Pending."

**Step 2: Trigger the scenario**  
Make.com watches for new rows. When it sees "Pending," it grabs the keyword and sends it to the OpenAI API with this prompt structure:

> Write a 1,000-word guide on [keyword] for beginner affiliate marketers. Use H2 headings, a short introduction, actionable steps, and a conclusion. Avoid fluff and generic filler.

**Step 3: Create a WordPress draft**  
The automation posts the returned text to my WordPress site via the REST API as a **draft**, not a published post. It never goes live without my eyes on it.

**Step 4: Human polish**  
I open the draft, add one original screenshot or image, insert a personal example from my own sites, and rewrite the introduction so it sounds like me. Then I hit publish.

**Step 5: Close the loop**  
The automation writes the published URL back to the sheet and flips the status to "Done."

## What the numbers look like

I run 10 to 15 posts through this system each month. The initial setup took one Saturday. Each article costs roughly $0.40 in API tokens. Instead of three hours of writing, I spend about twelve minutes editing per post.

## The honest trade-off

The drafts are structurally clean but generic. If I published them untouched, they would sound like every other AI-generated site. I have to inject at least one personal story, opinion, or specific data point per article, or readers will bounce and rankings will suffer.

Automation handles the volume. I still handle the voice.
