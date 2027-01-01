# AI workflows

# How I Built a Repeatable AI Workflow That Runs Without Me

I sit down at my desk with a blank Notion page and a CSV of 200 product descriptions. I do not write them by hand anymore. I built a pipeline that takes raw inputs, runs them through a large language model, cleans the output, and pushes it to a publishing queue—all while I am away from the keyboard.

Here is the exact setup I use.

**Step 1: Capture the input.**  
I maintain a Google Sheet with three columns: product name, raw features, and target tone. When a new row is added, Make.com detects it within two minutes. I pay $20 a month for the Make plan that handles this volume.

**Step 2: Send it to the model.**  
Make.com posts the row to the OpenAI API with a system prompt I wrote once and never touch. The prompt tells the model to convert bullet features into a 100-word description, avoid passive voice, and include the product name in the first sentence. The API call costs roughly $0.02 per item.

**Step 3: Route to review.**  
The model’s response lands in a Notion database titled “AI Drafts.” I set a filter so anything with a confidence flag below 90 percent shows up in my “Needs Edit” view. Everything else moves automatically to “Ready to Publish.”

**Step 4: Publish.**  
When I change a Notion status to “Approved,” a second Make scenario pushes the text to WordPress via the REST API and schedules it for the next available slot. The entire loop takes about 45 seconds per item.

I used to spend roughly 20 minutes rewriting each description manually. Now I spend about two minutes auditing a batch of fifty, and the rest runs unattended.

The honest trade-off is voice drift. The model consistently nails structure and grammar, but it smooths out the idiosyncratic phrasing that makes our brand sound human. I still spend one hour every week reading a random sample of published pieces and rewriting the ones that sound generic. If I skip that audit, the output is clean but forgettable.

If you are starting from zero, begin with one repetitive writing task, one spreadsheet, and one API connection. Do not try to automate your entire content operation in a single weekend. Build one leg of the pipeline, watch it fail a few times, fix the breaks, and then add the next leg.
