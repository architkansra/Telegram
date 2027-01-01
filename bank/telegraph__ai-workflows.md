# AI workflows

# My AI Workflow: The Exact Tools and Steps I Use

I stopped copying and pasting between chat windows. Instead, I built a workflow that takes a request, processes it through AI, and files the result where it belongs—without me touching it twice.

Here is the stack I run:

- **Make.com** for orchestration  
- **OpenAI API** for reasoning and drafting  
- **Google Sheets** as the input log  
- **Slack** for final alerts  
- **Notion** for long-term storage  

The flow has four steps.

**Step 1: Intake.** A form submission lands in a Google Sheet row. Make watches that sheet and triggers when a new row appears.

**Step 2: Processing.** The row’s text goes to the OpenAI API with a system prompt I wrote. The prompt tells the model to extract the request type, summarize the core need, and draft a first response in under 150 words.

**Step 3: Review queue.** The output writes back to a second sheet tab labeled “Pending.” I scan it once a day. If the draft looks right, I mark it “Approved.”

**Step 4: Delivery.** Approved rows push to Notion as a new page and ping me in Slack with a link.

The numbers I track: it takes about 90 seconds from submission to draft, compared to 20 minutes when I did it manually. The API costs average $30 per month. I process roughly 60 requests weekly.

The honest limitation is rigidity. If a submission uses phrasing outside my prompt’s training examples, the AI misclassifies the request and writes a draft that misses the point. I still have to review every output before it goes live, so the system saves time but does not remove oversight.
