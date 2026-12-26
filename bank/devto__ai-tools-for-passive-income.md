# AI tools for passive income

# AI Tools for Passive Income

I have built multiple passive income streams using AI tools that run with minimal daily intervention. Below is a practical walkthrough of the systems I use, the specific numbers involved, and the trade‑off I keep in mind.

## Content creation with language models  

I start by generating short articles or listicles that can be posted on platforms that pay per view or per subscription. I use the OpenAI API with the **text‑davinci‑003** model. The cost is roughly **$0.02 per 1,000 tokens**. To keep expenses predictable, I cap the daily token budget at **$5**, which translates to about **250,000 tokens** per month.  

**Steps**  
1. Write a concise prompt that specifies the topic, desired word count (800‑1,200 words), and a list of sub‑headings.  
2. Run the prompt through a Python script that calls the API, stores the raw response in a Google Sheet, and tags the entry with a “ready” flag.  
3. Use a second script to perform a quick quality check: run the text through a readability scorer (Flesch‑Kincaid) and verify that the keyword density stays under 2 %.  
4. When the “ready” flag appears, a Zapier workflow triggers a posting to **Medium** and **Substack**. The zap adds a canonical URL, formats the markdown, and schedules the article for publication at a set time (the scheduling itself is a one‑time setup, after which the flow runs automatically).  

The concrete numbers are: **$0.02 per 1,000 tokens**, **$5 daily budget**, **800‑1,200 words per article**, **2‑3 minutes of script runtime**, and **1‑minute Zapier setup**.

## Image generation for e‑book covers  

I create e‑book covers and thumbnail images using **Stable Diffusion** on a dedicated GPU. My setup costs about **$300** for the hardware and **$15** per month for electricity. Each cover generation consumes roughly **30 seconds** of GPU time and uses **200 MB** of VRAM.  

**Steps**  
1. Draft a brief description of the cover (genre, main visual element, color palette).  
2. Feed the description into a local **Automatic1111** web UI with the “portrait” model checkpoint.  
3. Adjust the prompt iteratively until the preview matches the vision; then click “Generate”.  
4. Upscale the final image with **Upscale.media** (free tier) to 300 dpi for print.  
5. Upload the cover to **Amazon KDP** or **Gumroad** alongside the manuscript.  

The trade‑off here is that the initial hardware outlay is non‑trivial, and occasional GPU driver updates can interrupt the workflow, requiring a brief pause to re‑configure the environment.

## Automation with workflow tools  

Beyond content and images, I rely on **Zapier** and **IFTTT** to keep the entire pipeline moving without manual clicks. For example, a Zap can:  

- Detect a new row in the Google Sheet (the “ready” flag).  
- Call the Medium API to publish the article.  
- Post a teaser tweet via the Twitter API.  
- Log the earnings from each platform into a separate sheet for bookkeeping.  

Each Zap takes about **10 minutes** to configure the first time, after which it runs continuously. The only recurring cost is the **$20‑per‑month** Zapier plan for multi‑step workflows.

## Monetization platforms  

I distribute the generated articles to
