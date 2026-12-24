# Automation side hustles

## Automation Side Hustles: Building Passive Income with Code

I run several automated side hustles that generate steady extra income, and I’ll walk you through the most reliable ones.

### 1. Price‑Tracking Bot for Niche E‑Commerce
I built a Python script that scrapes product prices from three competitor sites using **BeautifulSoup** and **Selenium**. The script runs on a **DigitalOcean droplet** with a **cron** job that executes every 12 hours. Price data are stored in a **Google Sheet** via the **gspread** library, and a simple **Zapier** workflow sends an email alert when a product drops more than 10 % below my target price. I charge a subscription of $15 per month to a small group of hobbyist resellers; the bot currently brings in about $600 per month after a one‑time setup cost of roughly $200 for the server and tooling.

### 2. Automated Social‑Media Content Generator
I created a **Node.js** microservice that pulls trending headlines from the **RSS** feed of a niche blog, generates short captions with the **OpenAI API**, and schedules posts on **Twitter**, **LinkedIn**, and **Instagram** using their respective APIs. The service runs on **Render** and is triggered by **GitHub Actions** whenever I add a new headline list. I monetize the output by offering a “done‑for‑you” package at $30 per month per client, and I have 12 active clients, which yields roughly $360 per month. The only limitation here is the need for constant API quota monitoring; if a platform changes its rate limits, the service may miss scheduled posts.

### 3. Lead‑Capture Form with AI Qualification
On a personal blog built with **WordPress** and **Elementor**, I embedded a **Typeform** form that asks visitors for their email and a brief project description. The form data are sent to an **Airtable** base via **Zapier**, where an **OpenAI** prompt evaluates the lead’s relevance and assigns a score. High‑scoring leads are automatically added to a **Mailchimp** campaign that offers a premium consulting service priced at $200 per month. In the past month, the form captured 45 leads, and 5 of them converted, generating $1,000 in recurring revenue. The trade‑off is that the AI qualification step adds a small latency (about 2–3 seconds per submission) and occasional misclassifications, which means I must manually review a handful of leads each week.

### 4. Affiliate‑Driven Review Site with Dynamic Content
I set up a **Django** site that publishes automated product reviews. The site pulls product specifications from an **API** (e.g., **RapidAPI**), uses **LangChain** to generate SEO‑optimized text, and stores images in **Cloudinary**. Each article includes an affiliate link to **Amazon**; when a visitor clicks and completes a purchase, I earn a commission. By publishing 30 articles per month, I consistently see an average commission of $25 per article, resulting in roughly $750 per month. The main drawback is the initial content creation cost: writing the first batch of 100 articles took about 40 hours, and the site requires ongoing maintenance to keep the API integration functional.

### 5. Simple SaaS Tool for Image Text Extraction
I developed a lightweight **Python** Flask app that uses **Tesseract OCR** and **FFmpeg** to extract text from images and PDFs. Users upload a file, receive the extracted text via **Slack** webhook, and can download a CSV. I price the service at $
