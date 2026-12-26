# Content automation

# How I Automate Content Without Losing My Voice

I used to write every article by hand until I missed a deadline and lost a long-term client. That mistake forced me to build a content automation system that handles the repetitive parts of publishing while I keep control of the final output. Here is how the workflow works, what tools I use, and where it falls short.

## The setup

My automation stack consists of four pieces:

- A spreadsheet where I log topic ideas and status
- An automation platform that watches the spreadsheet and moves data between apps
- An AI writing API that generates first drafts
- WordPress, where I edit, schedule, and publish

I do not use a single “push button” solution. Instead, I connect tools through APIs so each piece does one job well.

## The workflow step by step

**Step 1: Log the idea.**  
I open a spreadsheet and add a row with the target keyword, a one-sentence angle, the desired word count, and a status column set to “idea.” I aim for 800 to 1,500 words per post depending on the topic.

**Step 2: Trigger the draft.**  
When I change the status to “ready,” the automation platform detects the update, pulls the row data, and sends a prompt to the writing API. The prompt includes the keyword, the angle, the word count target, and a style instruction to avoid passive voice and keep sentences under twenty-five words where possible.

**Step 3: Receive the draft.**  
The API returns text in under a minute. The automation platform pushes that text into WordPress as a draft post using the REST API. The post title is the keyword phrase, and the body is the raw AI output.

**Step 4: Human edit.**  
I open the WordPress editor and rewrite the first two paragraphs. I add a specific example from my own experience, insert at least one internal link to an older post, and replace generic transitions with phrasing that sounds like me. I also set a featured image and choose a publish date.

**Step 5: Publish.**  
I schedule the post for the next available slot in my editorial calendar. I usually publish three posts per week across the sites I manage.

## Numbers I track

- Time spent drafting by hand: about four hours per post
- Time spent editing an automated draft: about forty-five minutes per post
- Posts produced per week: three
- Monthly API cost: roughly twenty-five to forty dollars depending on volume
- Error rate from the automation platform: less than one failed transfer per month

## The honest limitation

Automated drafts are clean, but they are generic. If I publish them exactly as generated, the content reads like every other site using the same tool. I have to rewrite the opening, inject personal examples, and tighten the conclusion, or the piece will not connect with readers. The automation saves time on production, but it does not remove the need for editorial judgment.
