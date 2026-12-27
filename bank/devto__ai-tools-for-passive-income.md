# AI tools for passive income

# AI Tools for Passive Income  

I have built several streams that generate money without daily hands‑on work. Below is a step‑by‑step account of the tools, numbers, and processes I use, plus the single trade‑off I accept.

## Automated Blog Posts  

1. **API subscription** – I signed up for the OpenAI API and set a $50 monthly spend limit.  
2. **Prompt library** – I created a CSV file with 20 seed keywords and a template prompt that asks for a 500‑word article in Markdown.  
3. **Python script** – Using Python 3.11 and the `openai` library, the script reads the CSV, calls the `text-davinci-003` endpoint, and writes each article to a `.md` file.  
4. **WordPress posting** – I installed the WP‑CLI tool and added a cron job that runs the script every 12 hours. The job uses `wp post create --post_type=post --post_status=draft` to schedule each file for automatic publication at midnight.  
5. **Revenue** – After 3 months of consistent output, the site averages $5 per post from ad revenue. With 12 posts per week, that equals roughly $300 per month.

## AI‑Generated Design Assets  

1. **Model choice** – I use Stable Diffusion XL on a local RTX 4090 GPU.  
2. **Batch workflow** – A Python script iterates over 100 product‑type descriptors (e.g., “minimalist notebook cover”, “vintage coffee mug illustration”) and outputs PNG files at 300 dpi.  
3. **Marketplace** – I list the assets on Etsy and Creative Market. Each sale yields a 30 % commission after platform fees.  
4. **Volume** – I upload 20 new designs per week. At an average price of $15 per sale and a 30 % commission, the weekly passive earnings are about $90, or $360 per month.

## Chatbot Affiliate Funnel  

1. **Platform** – I deploy a Dialogflow CX bot on a Google Cloud Function.  
2. **Trigger** – The bot greets visitors who spend more than 30 seconds on a landing page and offers a free e‑book in exchange for an email address.  
3. **Email sequence** – Using MailerLite, a 5‑email series delivers value and includes affiliate links to a SaaS tool.  
4. **Conversion rate** – Historically, 2 % of bot‑captured leads click an affiliate link and convert, generating an average $25 commission per sale.  
5. **Result** – With 500 leads per month, I earn roughly $250 monthly without any additional content creation.

## Niche Data Site  

1. **Data source** – I query the Open‑Exchange Rates API for historical cryptocurrency price data.  
2. **Processing** – A nightly Python script cleans the data, calculates 30‑day moving averages, and stores the results in a PostgreSQL table.  
3. **Monetization** – The site hosts a subscription model where members pay $5 per month for ad‑free access and premium analysis.  
4. **Subscribers** – After 6 months of steady traffic, I have 120 active subscribers, delivering $600 per month in recurring revenue.

## The Trade‑Off  

The biggest limitation I accept is the upfront compute cost. Running the Stable Diffusion batch jobs on
