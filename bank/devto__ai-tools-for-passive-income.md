# AI tools for passive income

# AI Tools for Passive Income

I have built several streams that generate money without daily hands‑on work. Below is how I set them up, the tools I use, the concrete steps I follow, and the one trade‑off I keep in mind.

## AI‑Generated e‑Books

1. **Pick a niche** – I focus on “productivity hacks for freelancers.”  
2. **Prompt the model** – Using the OpenAI API, I send a prompt like “Write a 5,000‑word guide on time‑blocking techniques for freelancers, divided into 10 chapters.”  
3. **Generate** – The API returns roughly 2,000 tokens, which costs about $0.04. I run the call three times to reach the target word count.  
4. **Edit and format** – I import the output into Scrivener, add headings, and export a PDF.  
5. **Publish** – I upload the PDF to Amazon KDP, set the price at $4.99, and let the platform handle distribution.  
6. **Automation** – A Zapier workflow watches the KDP dashboard; when a sale occurs, it adds the revenue to a Google Sheet that feeds a simple dashboard I built in Google Data Studio.

**Result:** With an initial investment of $200 for the API calls and $150 for the Scrivener license, the e‑book generates roughly $300 in royalties each month, requiring only occasional proofreading.

## AI‑Generated Stock Images

1. **Select a model** – I use Stable Diffusion XL on a $500 GPU that I bought outright.  
2. **Create prompts** – I write prompts such as “Minimalist flat‑lay of a coffee cup and notebook on a wooden desk, soft natural light.”  
3. **Batch generation** – I run a script that produces 100 images per hour, storing them in a folder on Amazon S3.  
4. **Upload** – I sign up for Adobe Stock and Shutterstock contributor accounts. The upload process is manual the first time, but after the initial 500 images I set up a script that pushes new files via the Adobe Stock API.  
5. **Royalties** – Each download earns about $0.30; with 2,000 downloads per month the stream adds $600 to my passive income.

**Result:** The upfront hardware cost is the main limitation; it takes several months to recoup the $500 investment, but once the pipeline runs, the ongoing expense is essentially zero.

## Affiliate‑Driven AI Tools Review Site

1. **Domain and hosting** – I register a domain and use a low‑cost shared host ($5 per year).  
2. **Content generation** – I employ a fine‑tuned LLaMA 2 model on a modest cloud VM ($10 per month) to produce 800‑word reviews of AI tools such as “Zapier,” “Notion AI,” and “Runway.”  
3. **SEO optimization** – I feed the articles into Surfer SEO, targeting keywords with a difficulty score below 30.  
4. **Affiliate links** – Each review contains three affiliate links; I use ThirstyAffiliates to cloak and track clicks.  
5. **Traffic** – I schedule weekly posts, and the site’s organic traffic grows steadily without paid ads.

**Result:** After six months the site earns roughly $150 in affiliate commissions each month, with the only ongoing cost being the VM and domain renewal.

## One Honest Limitation

The biggest trade‑off
