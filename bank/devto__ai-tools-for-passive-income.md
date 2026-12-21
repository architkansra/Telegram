# AI tools for passive income

# AI Tools That Generate Passive Income

I have explored several AI tools that can create streams of income without constant oversight. Below is a practical walkthrough of three setups I have used, the specific tools involved, the steps required, and the concrete numbers I observed.

## 1. Automated Content Generation for Affiliate Sites  

**Tool:** OpenAI ChatGPT API (gpt‑3.5‑turbo)  
**Cost:** $0.02 per 1,000 tokens (approximately $5 per month for a modest output)  
**Setup Steps:**  
1. Create a free OpenAI account and obtain an API key.  
2. Write a Python script that sends a prompt such as “Write a 500‑word SEO‑optimized article about sustainable home office setups with affiliate links for XYZ product.”  
3. Use the `requests` library to call the API, capture the response, and save it to a Markdown file.  
4. Schedule the script with GitHub Actions to run once daily, generating a new article each run.  
5. Publish the Markdown file to a static site hosted on Netlify; the site pulls the latest file automatically.  

**Numbers I observed:**  
- Each article averages 500 words and includes two affiliate links.  
- After three months of consistent publishing, the site generates roughly fifty dollars per execution.  
- The total monthly expense for API usage stays under ten dollars.  

**Limitation:** The upfront work required to design prompts and integrate the script takes a substantial number of hours before any revenue appears, and the earnings fluctuate with the relevance of the chosen topics.

## 2. AI‑Powered Graphic Creation for Print‑On‑Demand  

**Tool:** Stable Diffusion web UI (hosted on a modest cloud VM)  
**Cost:** $10 per month for the VM plus $0.01 per image generated.  
**Setup Steps:**  
1. Spin up a small Ubuntu VM (2 CPU, 4 GB RAM) on a cloud provider.  
2. Install Docker and pull the official Stable Diffusion image.  
3. Create a simple Python script that generates a prompt like “Retro coffee mug design with minimalist line art, high contrast, suitable for a t‑shirt.”  
4. Run the script to produce 20 images per day, saving them as PNG files.  
5. Upload the PNG files to a print‑on‑demand platform (e.g., Redbubble) via their API.  

**Numbers I observed:**  
- Each design sells for roughly five dollars, and the platform takes a 30 % cut.  
- On average, the script yields about twenty dollars per day after platform fees.  
- The monthly VM cost and image‑generation fees remain under fifteen dollars.  

**Limitation:** The quality of the output depends heavily on prompt engineering; low‑effort prompts can result in generic images that sell poorly, reducing the passive nature of the income.

## 3. AI‑Driven Chatbot for Lead Generation  

**Tool:** Dialogflow CX (Google Cloud)  
**Cost:** $0.03 per active user request (approximately $8 per month for a low‑traffic bot)  
**Setup Steps:**  
1. Define intents for common questions about a niche service (e.g., “How to choose a home security system”).  
2. Connect the bot to a Google Sheet that stores qualified leads.  
3. Embed the chat widget on a simple WordPress site using the provided iframe code.  
4. Set up a Zapier workflow that sends new sheet rows to
