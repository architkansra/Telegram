# AI workflows

# Building an AI Workflow That Earns While You Sleep

I used to spend entire mornings rewriting product descriptions for my affiliate sites. It took four hours and left me too exhausted to publish anything else that day. The bottleneck was always the blank page. I fixed it by chaining a few tools together so the first draft writes itself before I ever open the editor.

Here is the exact workflow I run.

**Step 1: Feed the machine a keyword list**  
I keep a Google Sheet with three columns: target keyword, audience pain point, and desired word count. I add ten rows at a time. No copywriting happens here. I am only collecting data.

**Step 2: Generate the draft with one trigger**  
I use Make.com to watch that sheet. When a new row appears, it sends the keyword and pain point to an AI model with a strict prompt: write a 900-word buying guide, include a short introduction, three product sections with pros and cons, and a conclusion. No fluff. The model returns the text in about ninety seconds.

**Step 3: Format and push to the site**  
The same Make scenario takes the AI output, converts the markdown headers into WordPress blocks, and creates a draft post. It also generates a meta description and a slug based on the keyword. I do not touch the site during this part.

**Step 4: My human edit**  
I open each draft and spend eight minutes checking facts, swapping in my own affiliate links, and reading it aloud to catch robotic phrasing. If the AI invented a product feature, I delete it. That is the only writing I do.

**Step 5: Schedule and repeat**  
I set the post to publish and move to the next row. Ten keywords become ten drafts. I usually batch this once and let it run.

The numbers changed quickly. I went from publishing four articles a month to sixteen without hiring anyone. Each finished article earns between $25 and $60 in affiliate commissions over time, and the marginal cost of producing another one is basically the price of a few API calls.

The honest limitation is this: the AI occasionally hallucinates specifications or cites sources that do not exist, so I cannot fully automate the quality check. I still have to read every draft before it goes live, which means the workflow saves me time but not all of my attention. If you try to skip that step, the errors show up in comments and refund requests.
