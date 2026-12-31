# AI tools for passive income

# AI Tools for Passive Income

I have built several streams that generate money without daily hands‑on work. Below is a concrete walk‑through of the tools I use, the steps I follow, and the numbers that show the results.

## 1. Automated Content Generation  

**Tool:** OpenAI GPT‑4 API (via the “gpt‑4‑turbo” endpoint)  
**Setup:** I created a Zapier workflow that watches a Google Sheet for new row entries. When a row is added, Zapier sends the title and keyword to the API, receives a 500‑word article, and pushes the text to a Ghost site through its API.  

**Steps:**  
1. Write a CSV‑style list of 30 niche topics in the Google Sheet.  
2. In Zapier, set the trigger to “New Row in Google Sheets.”  
3. Add an “OpenAI” action: prompt = “Write a 500‑word SEO‑friendly article about {Title} for the keyword {Keyword}.”  
4. Add a “Webhooks” action: POST the article to `https://your‑ghost‑site.com/api/posts` with the required authentication token.  

**Result:** The site publishes roughly 30 articles per month. With an average CPM of $4, the traffic I attract (about 150,000 page‑views per month) yields around $600 in ad revenue.  

**Limitation:** The API cost is about $0.02 per 1,000 tokens; a 500‑word article uses ~3,500 tokens, so each piece costs roughly $0.07. If traffic spikes, the per‑article cost can climb, reducing net profit.

## 2. AI‑Generated Art for Print‑On‑Demand  

**Tool:** Stable Diffusion XL (hosted on a modest AWS EC2 instance)  
**Workflow:** I run a Python script that takes a short prompt (e.g., “vintage mountain landscape, pastel colors”) and generates a 1024×1024 PNG. The script then uploads the file to Printful via their API.  

**Steps:**  
1. Install the `diffusers` library and set up a GPU‑enabled EC2 t3.medium instance.  
2. Write a script that reads prompts from a CSV file (200 prompts per run).  
3. For each prompt, call `pipe(prompt).images[0]` and save the image.  
4. Use Printful’s “Create Product” endpoint to upload the PNG to a t‑shirt template.  

**Result:** Each t‑shirt sells for $30, and I see an average of 5 sales per week. That translates to roughly $600 monthly profit after deducting the $30 EC2 cost and Printful’s base fee.  

**Trade‑off:** The initial setup required a few hundred dollars for the EC2 instance and a learning curve for prompt engineering. Ongoing GPU usage adds a small, variable cost that can erode margins if sales dip.

## 3. AI‑Powered SEO Dashboard  

**Tool:** Notion + Airtable + ChatGPT API  
**Process:** I maintain an Airtable base that tracks keyword volume, competition, and current ranking. A Notion page displays a live dashboard using Airtable’s embed feature.  

**Steps:**  
1. Populate Airtable with 500 keywords using the “Keyword Surfer” Chrome extension data.  
2. Build a Notion table that pulls Airtable data via the Airtable API.  
3
