# AI tools for passive income

# Leveraging AI for Sustainable Passive Income

I have built a modest passive income stream by combining a content‑driven website with AI‑generated articles, affiliate marketing, and display ads. The system runs continuously with minimal day‑to‑day oversight, allowing earnings to accrue while I focus on other projects.

## Tool stack and costs  
- **Domain and hosting:** I rent a DigitalOcean droplet for $5 USD per month; the site runs on a LAMP stack.  
- **AI content generation:** I use the OpenAI API (GPT‑3.5) via the “text‑davinci‑003” model. My typical monthly usage is 500 k tokens, costing roughly $10 USD.  
- **Image creation:** For accompanying visuals I run Stable Diffusion on a $5 USD per month GPU instance (a single‑GPU VM).  
- **SEO and keyword research:** I employ Ahrefs’ free keyword explorer for initial research, then refine topics with Surfer SEO’s content planner (subscription $29 USD per month).  
- **Automation:** I set up Zapier “Zaps” that trigger a GitHub Action to push new markdown files to the repo, which automatically rebuilds the site via Netlify. Social posts are scheduled through Buffer (free tier).  

## Step‑by‑step workflow  
1. **Niche selection** – I target evergreen topics with steady search volume, such as “home office ergonomics” and “budget travel gear.”  
2. **Keyword research** – Using Ahrefs, I pull 20–30 long‑tail keywords per month, noting search volume and keyword difficulty.  
3. **Prompt engineering** – I craft prompts that include the target keyword, desired word count (1500–2000 words), and a brief outline. Example prompt: “Write a 1800‑word article about budget travel gear, include a H2 heading for each category, and embed three affiliate link placeholders.”  
4. **Content generation** – The API returns the draft in under a minute. I run the output through a quick quality check, correcting factual errors and adding personal anecdotes to avoid generic phrasing.  
5. **Image production** – I feed the article’s main headings into Stable Diffusion to generate royalty‑free illustrations, saving the files in the `assets/` folder.  
6. **SEO optimization** – Surfer SEO suggests keyword density, heading structure, and word count; I adjust the draft accordingly.  
7. **Publishing automation** – A Zapier workflow watches the GitHub repo; when a new markdown file appears, the Netlify build triggers, pushing the article live.  
8. **Affiliate integration** – I insert affiliate links from Amazon, ShareASale, and CJ Affiliate, using tracking IDs that I monitor in the respective dashboards.  
9. **Monetization** – Display ads from Media.net are added via an async script; revenue is tracked in the Media.net console.  

## Revenue snapshot (as of the latest full month)  
- **Affiliate commissions:** $120 USD  
- **Ad revenue:** $45 USD  
- **Total passive earnings:** $165 USD  

## Honest limitation / trade‑off  
The primary trade‑off is the need for ongoing quality control. AI‑generated drafts are often generic and require manual editing to incorporate expertise, personal experience, and accurate data. This editing step consumes time that could otherwise be spent on pure automation, meaning the system is not fully “set‑and‑forget” without some hands‑on work each week.

By keeping the tool costs low, automating publishing, and focusing on evergreen topics, the setup delivers a reliable stream of passive income that persists without seasonal fluctuations or reliance on fleeting trends.
