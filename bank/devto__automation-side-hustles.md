# Automation side hustles

# Automation Side Hustles

I built a side hustle that runs a Python script triggered by a new row in a Google Sheet via Make.com, which then calls the ChatGPT API to generate a short article, formats it in Markdown, and posts it to a WordPress site using the REST API.  

**Tools and steps**  
- **Google Sheet** holds a list of 30 niche topics.  
- **Make.com** watches the sheet; when a new row appears, it sends the text to the **ChatGPT API**.  
- A **Python script** runs on a cheap VPS (DigitalOcean droplet) that pulls the API response, adds front‑matter, and uses **wp‑api** to publish the post.  
- **WordPress** stores the article; I schedule it to publish automatically.  

**Numbers**  
- I run the workflow about 15 times each month, producing 15 articles.  
- Each article takes roughly three hours from trigger to publish.  
- The total monthly revenue from ad revenue and affiliate links averages $600.  
- My time investment is about three hours per cycle, which I can fit around my main job.  

**One honest limitation**  
The trade‑off is that the system can break if the ChatGPT API changes its pricing or rate limits; I have to monitor usage closely and occasionally adjust the prompt to stay within the free tier, which adds a small maintenance overhead.  

If you prefer a lower‑maintenance route, you can use **Zapier** to connect **Stripe** payments to **Airtable**, then let a **Make.com** scenario generate a newsletter in **Mailchimp**. The numbers there are similar: 10 newsletters per month, $300 revenue, and about two hours of weekly setup. Both paths illustrate how a few well‑chosen tools can turn a simple trigger into a steady side income without needing a full‑time commitment.
