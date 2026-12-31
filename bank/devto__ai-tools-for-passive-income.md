# AI tools for passive income

## AI Tools for Passive Income

I have built a small portfolio of AI‑driven assets that generate revenue without daily hands‑on work. Below is a step‑by‑step outline of the tools I use, the concrete numbers involved, and the trade‑off I accept.

### 1. Content Generation with GPT‑4 API  
I call the GPT‑4 endpoint through a simple Python script. The script pulls a prompt template, sends the request, and stores the response in a markdown file.  
- **Prompt template**: “Write a 800‑word evergreen guide on how to automate X using AI.”  
- **Token budget**: 20,000 tokens per billing cycle, which translates to roughly five 800‑word articles.  
- **Cost**: $12 per cycle, based on the current pricing.  

### 2. Automated Publishing with Zapier  
Zapier watches a folder in Google Drive where the markdown files land. When a new file appears, the Zap triggers the WordPress REST API to create a draft post, inserts the content, and schedules publication for a future date (set to “auto‑publish after 24 hours”).  
- **Tools**: Zapier, WordPress REST API, Google Drive.  
- **Steps**:  
  1. Create a Zap with a “New File in Folder” trigger.  
  2. Add an “HTTP Request” action that POSTs to `https://yourdomain.com/wp-json/wp/v2/posts` with the markdown body.  
  3. Enable “Publish later” and set the delay to 24 hours.  

### 3. Affiliate Monetization  
Within each article I place two affiliate links from a partner program that pays a 25 % commission on sales. The links are inserted via a small Python function that replaces placeholders with the appropriate URL.  
- **Average earnings**: $150 per month from click‑throughs, based on a 5 % conversion rate.  

### 4. Digital Product Sales via Gumroad  
I package a short “cheat sheet” derived from the same AI‑generated content and list it on Gumroad. The product page is linked from the blog posts.  
- **Price**: $9.99 per download.  
- **Sales volume**: 12 downloads per month, yielding $120 in revenue.  

### 5. Newsletter Automation with Make  
Make (formerly Integromat) extracts the title and a 150‑word excerpt from each newly published post and appends it to a MailerLite list. Subscribers receive a weekly digest that includes a “link of the week” to the latest article.  
- **Tool chain**: Make, MailerLite API, RSS feed from WordPress.  

### Honest Limitation / Trade‑off  
The primary trade‑off is the recurring API expense. If the volume of generated content spikes, the token consumption rises, and the cost can climb faster than the revenue generated, turning what feels passive into an active financial monitoring task. Balancing the number of articles against the token budget is essential to keep the model truly passive.  

### Summary  
By chaining GPT‑4 content creation, Zapier‑driven publishing, affiliate links, a Gumroad product, and Make‑powered newsletter automation, I maintain a stream of income that requires only occasional budget checks. The system runs continuously, and each component is replaceable, making it a resilient example of AI‑enabled passive earnings.
