# AI tools for passive income

# AI Tools for Passive Income

I’ve experimented with several AI‑driven streams that generate revenue without constant hands‑on work. Below is a concrete walkthrough of two setups that have reliably produced cash flow, along with the trade‑offs I’ve encountered.

## 1. Prompt‑Bundle SaaS

### What I built
- **Product**: A collection of custom Midjourney prompt bundles (fantasy, sci‑fi, portrait styles).  
- **Delivery**: Digital download via a Gumroad page.  
- **Pricing**: $15 per bundle.  

### Steps and tools
1. **Prompt generation** – I used the OpenAI GPT‑4 API (python‑openai library, version 1.54) to create 30 variations for each style.  
2. **Formatting** – A simple Jinja2 template turned the raw text into nicely formatted markdown files.  
3. **Hosting** – The files are stored in a private GitHub repository; a GitHub Action runs on each push to update the Gumroad product automatically.  
4. **Automation** – Zapier connects the GitHub Action to a Slack webhook, notifying me when a new bundle is live.  

### Numbers
- **Monthly sales**: ~30 bundles → $450 gross.  
- **Stripe fees** (2.9 % + $0.30) reduce net to about $410.  
- **Time investment**: ~5 hours per week for prompt tweaking and repository updates.  

### Limitation
The main trade‑off is the need for high‑quality prompts. Poorly crafted prompts produce low‑quality images, which leads to negative reviews and extra revision time, eroding the passive aspect.

## 2. AI‑Generated Mini‑Ebooks

### What I built
- **Product**: Short, niche e‑books (30–50 pages) on programming topics (e.g., “Debugging Python Scripts”).  
- **Sales channel**: Amazon Kindle Direct Publishing (KDP).  

### Steps and tools
1. **Idea sourcing** – I run a Python script (Python 3.11) on a $5 DigitalOcean droplet that pulls the top 10 trending questions from r/learnprogramming each week.  
2. **Content generation** – The script sends each question to the OpenAI GPT‑4 API, asking for a concise explanation and a step‑by‑step guide.  
3. **Formatting** – Pandoc converts the plain text into a Kindle‑ready MOBI file.  
4. **Publishing** – I upload the MOBI file through the KDP dashboard, set the price at $2.99, and enable the 70 % royalty option.  

### Numbers
- **Monthly earnings**: ~150 sales → $450 gross.  
- **Royalty after KDP fees**: roughly $315 net.  
- **Compute cost**: $0.50 per month for the droplet, negligible compared to revenue.  

### Limitation
The trade‑off here is the upfront content quality control. The AI sometimes omits critical details, requiring manual edits before the ebook is publishable, which adds a small but steady workload.

## Summary

Both models rely on the same core stack: an AI language model (GPT‑4), a lightweight server (Droplet or GitHub Actions), and a simple sales platform (Gumroad or KDP). They illustrate how AI can automate the creation component of a product, leaving only the delivery and marketing steps to generate passive cash flow.

The honest limitation across both is the need for continual prompt or content refinement. Without
