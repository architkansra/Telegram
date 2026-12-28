# Content automation

# How I Automate Content Publishing Without Losing Quality

I publish three articles a week across two sites, and I do not write them one by one in the WordPress editor. My content automation stack handles the blank page, the formatting, and the initial push to the server. I still edit every piece before it goes live, but the mechanical work is gone.

Here is the system I run.

## The tools in the stack

- **Airtable:** Content calendar and brief database. Each record holds the topic, target keyword, outline notes, status, and publish date.
- **Make:** Automation platform that watches Airtable and moves data between apps. I used Zapier first, but Make gives me more control over multi-step scenarios without paying per task.
- **OpenAI API:** Generates the first draft from the outline stored in Airtable.
- **Google Docs:** Holding area for human editing. The draft lands here before WordPress ever sees it.
- **WordPress REST API:** Receives the finished draft and creates a post in draft status.

## The workflow step by step

**1. Log the idea in Airtable**
I create a record with three fields: title, primary keyword, and a bullet-point outline. I set the status to "Ready." That single action starts the automation.

**2. Trigger the scenario**
Make watches the Airtable view for records where status equals "Ready." When a new record appears, the scenario pulls the title, keyword, and outline into variables.

**3. Generate the draft**
Make sends a prompt to the OpenAI API. The prompt includes the outline, the keyword, a word count target of 800 to 1,200 words, and a tone instruction. The API returns a draft, which Make writes into a new Google Doc named after the article title.

**4. Edit in Google Docs**
I open the Doc and spend roughly twenty minutes cleaning it up. I cut repetitive transitions, add internal links to older posts on my site, and replace generic examples with specific ones from my own work. This is the only part I do not automate.

**5. Push to WordPress**
When I change the Airtable status to "Scheduled," Make sends the Google Doc text to the WordPress REST API. It creates a new post, sets the title, inserts the body as HTML, assigns the category, and leaves the status as "Draft."

**6. Review and publish**
I open WordPress, preview the post, set a featured image, and click Publish. The whole process from Airtable record to published post takes me about forty-five minutes per article.

## What the numbers look like

Before automation, writing and publishing one article took me roughly three hours. Now, the end-to-end process is forty-five minutes, with twenty of those minutes spent on manual editing. I publish three posts per week across two sites, which means I reclaim about six hours weekly. The API cost per article is under twenty cents, and the Make scenario runs on a middle-tier plan that costs less than most single-purpose WordPress plugins.

## The honest limitation

Automation is excellent at structure, but it is weak at original insight. The drafts it produces read cleanly, yet they lack personal anecdotes, proprietary data, and strong opinion. If I publish without the Google Docs editing pass, time-on-page drops and comments dry up. The trade-off is clear: I gain speed, but I must still spend twenty minutes per article adding voice and depth, or the content performs like generic filler.

## Final note

Content automation works best when it removes the mechanical steps, not the thinking. I use it to get from outline to draft fast, then I treat the draft as raw material. The system only earns its keep if the final article still sounds like it was written by a person.
