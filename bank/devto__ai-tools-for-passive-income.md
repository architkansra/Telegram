# AI tools for passive income

# Leveraging AI Tools for Sustainable Passive Income

I discovered a set of AI tools that let me generate revenue without constant effort. Below is the exact workflow I use, the tools involved, the numbers that matter, and the single trade‑off I’ve learned to live with.

## 1. Choose a evergreen niche and define a content engine  

I focused on “productivity tips for freelancers.” The niche is broad enough to sustain interest but specific enough to rank for long‑tail keywords.  

**Steps**  
1. Write a list of 30 seed keywords (e.g., “time blocking for freelancers,” “invoice template free”).  
2. Use the **OpenAI API** (gpt‑3.5‑turbo) to generate a 1,200‑word article for each keyword.  
3. Store the output in a Google Sheet with columns for title, keyword, word count, and status.

**Numbers**  
- Cost per article: 1,200 tokens × $0.02 / 1,000 tokens = $0.024.  
- Daily budget: 10 articles → $0.24 per day.  
- Monthly compute cost: ≈ $7.20.

## 2. Automate publishing with a lightweight CMS  

I run a self‑hosted WordPress site on a $5 DigitalOcean droplet.  

**Steps**  
1. Install the **AI Writer** plugin (free version).  
2. Connect the plugin to the OpenAI API key.  
3. Set the plugin to pull the next article from the Google Sheet, format it with the chosen SEO plugin (Yoast SEO), and schedule it for publication at 2 AM server time.  

**Result**  
- 30 articles published in the first month.  
- Average page‑view count: 250 per article, total 7,500 page‑views.  
- Ad revenue (Google AdSense) = $0.12 per 1,000 page‑views → $0.90 per article → $27 total for the month.

## 3. Create a digital product using AI‑assisted writing  

I used **Jasper** (formerly Jarvis) to draft a 30‑page ebook titled “Freelance Financial Toolkit.”  

**Steps**  
1. Input the seed outline (5 chapters).  
2. Let Jasper generate 1,500 words per chapter (≈ 10,500 words total).  
3. Export the text as a PDF via the “Print” function.  
4. Upload the PDF to **Gumroad** and set the price at $19.  

**Numbers**  
- Jasper credit cost: 10,500 words ≈ 35,000 tokens → $0.70.  
- Gumroad fee: 8.5% + $0.30 per sale.  
- First 4 weeks: 20 sales → gross $380, net ≈ $342.  

## 4. Generate short video assets for ad‑supported platforms  

I employ **Runway** to turn text scripts into 60‑second videos.  

**Steps**  
1. Write a 150‑word script for each tip (≈ 30 seconds of spoken content).  
2. Feed the script into Runway’s text‑to‑video model; select a pre‑made template.  
3. Export the MP4 file and upload to **YouTube Shorts** with an ad‑friendly description
