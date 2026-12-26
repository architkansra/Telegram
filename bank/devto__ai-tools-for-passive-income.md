# AI tools for passive income

# AI Tools for Passive Income: A Practitioner's Guide

I have built multiple streams of passive income by integrating AI tools into my workflow. Below is a step‑by‑step account of the systems I use, the specific tools and numbers that keep the process running, and the single trade‑off I accept to maintain them.

---

## 1. Automated Blog Content with GPT

**Tool:** OpenAI GPT‑4 API (paid tier)  
**Cost:** Approximately $0.03 per 1,000 tokens; a typical 800‑word post costs about $0.08.  
**Setup Steps:**  

1. Create a prompt template that includes the target keyword, desired word count, and tone. Example:  

   ```
   Write a 800‑word article about {keyword} for a beginner audience. Use H2 headings, include a list of 3 actionable tips, and keep the tone conversational.
   ```  

2. Use a simple Python script (or Zapier) to send the prompt to the API and receive the response.  
3. Run the output through a lightweight editor script that checks for keyword density (aim for 1% ± 0.5%) and removes any duplicated sentences.  
4. Publish the article on a WordPress site using the WordPress REST API; schedule it with a cron job to auto‑publish at midnight.

**Result:** One article per day, automatically generated, edited, and published, feeding a niche affiliate site that earns ad revenue and affiliate commissions without daily manual writing.

---

## 2. AI‑Generated Ebooks and Lead Magnets

**Tool:** ChatGPT for outline creation + Atticus for manuscript formatting.  
**Steps:**  

1. Prompt ChatGPT to produce a 10‑chapter outline on a high‑interest topic (e.g., “Zero‑Waste Home Living”).  
2. Use the outline to generate each chapter (≈2,000 words) with the same API call as above.  
3. Export the text to a Google Doc, then run it through Atticus, which formats the manuscript for Kindle and PDF with a single click.  

**Numbers:** A 30‑page ebook typically costs $0.15 in API fees and yields a list price of $4.99 on Amazon KDP, delivering roughly a 70% royalty per sale.

**Limitation/Trade‑off:** The ebook’s content quality depends heavily on the initial outline; a weak outline leads to disjointed chapters that require extensive manual editing, reducing the “passive” aspect.

---

## 3. Stock Image and Video Libraries

**Tool:** DALL·E 3 for image generation, RunwayML for short video clips.  
**Process:**  

1. Define a theme (e.g., “remote work workspace”).  
2. Generate 20 unique images with a single DALL·E request, specifying style and resolution (1024×1024).  
3. Use RunwayML’s “text‑to‑video” feature to create 5‑second looping clips from the same prompt, costing about $0.02 per clip.  
4. Upload the assets to a royalty‑free marketplace (e.g., Shutterstock) using their bulk upload API.  

**Earnings:** On average, each image earns $0.25 per download; with 200 downloads per month, the passive income approximates $50. Video clips average $0.80 per download, with 30 downloads yielding $24.

**Trade‑off:** AI‑generated visuals may lack the nuanced branding or model releases required for commercial use, meaning occasional manual curation is needed to avoid rejection.

---

## 4. Chatbot Affiliate Funnels

**Tool:** ManyChat with GPT‑4 integration.  
**Implementation:**  

1. Build a Facebook Messenger bot that greets visitors and offers a free “budget planner” PDF.  
2. Use a prompt that generates a personalized budgeting tip based on user input (e.g., “I want to save $200 per month”).  
3. After the user confirms, the bot delivers a link to an affiliate product (e.g., a finance app).  

**Metrics:** The bot handles 150 conversations per day; a 5% conversion rate yields 7.5 sign‑ups daily. At a $10 commission per sign‑up, the monthly passive revenue is roughly $2,250.

**Limitation/Trade‑off:** The bot requires periodic updates to the prompt library to stay compliant with platform policies, which adds a small maintenance overhead.

---

## 5. Voiceover and Music Generation

**Tool:** ElevenLabs for voice
