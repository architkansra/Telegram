# AI tools for passive income

# AI Tools for Passive Income

I built a small AI‑powered ebook generator to create passive revenue. The system takes a narrow niche I know well, produces a short guide, and sells it through a static website that delivers the PDF automatically after payment.

## Concrete Setup

**1. Niche selection**  
I focused on “budget spreadsheet templates for freelancers.” The topic is specific enough to have repeat interest but broad enough to attract a modest audience.

**2. Prompt engineering**  
I crafted a prompt that instructs the model to output a 10‑page guide with headings, bullet points, and a downloadable spreadsheet link. The prompt stays unchanged, ensuring consistency.

**3. API call**  
I used OpenAI’s gpt‑3.5‑turbo endpoint via a simple Python script (requests library). Each request costs about 500 tokens, which translates to roughly $0.15 per guide. I limit daily usage to stay within a $15 monthly budget.

**4. Content formatting**  
The script writes the raw text to a markdown file. A Hugo static site generator converts the markdown into HTML pages. Hugo is run locally; the generated site is then pushed to a Git repository.

**5. Hosting**  
Netlify hosts the site for free up to 100 GB of bandwidth per month. My site uses less than 5 GB, so there is no hosting fee.

**6. Payment processing**  
I integrated Stripe Checkout. The price is set at $12 per guide. Stripe takes a 2.9 % + $0.30 fee per transaction, which I account for in my pricing model.

**7. Delivery automation**  
A Zapier workflow watches the Stripe “payment succeeded” event. It sends an email containing a secure link to the PDF file stored on Google Drive. The buyer receives the guide instantly without manual intervention.

## Results

Since launching, the site has generated an average of $150 per month. The cost side is limited to the API usage ($15), Stripe fees (≈5 % of revenue), and a $5 monthly Netlify plan for custom domain and extra bandwidth. The net profit margin stays around 70 %.

## Honest Limitation

The biggest trade‑off is reliance on a third‑party API. If token usage spikes, the monthly cost can rise quickly, and the model may produce factual inaccuracies that require manual editing. I accept this because the time saved on writing and distribution outweighs the occasional need for review.

## Step‑by‑Step Summary

1. Choose a tight niche with recurring demand.  
2. Write a prompt that yields a complete, self‑contained guide.  
3. Call the AI API via a short script; store output as markdown.  
4. Use Hugo to turn markdown into a static website.  
5. Deploy the site to Netlify (free tier).  
6. Set up Stripe Checkout at a fixed price.  
7. Connect Zapier to email the PDF link after payment.  

By following these concrete steps and keeping the cost structure simple, an AI‑driven guide can produce a steady stream of passive income without ongoing manual effort. The main drawback is the variable API expense and the need to verify the generated content, but the automation provides a reliable, low‑maintenance revenue stream.
