# AI tools for passive income

I built a resume‑builder using a low‑code platform (Bubble) and the OpenAI API. The core steps were:

1. **Define the scope** – a single page where a user inputs name, experience, and skills.
2. **Create the UI** – Bubble’s drag‑and‑drop interface let me prototype in a day.
3. **Integrate the API** – I wrote a server‑side call that sends the user’s text to `gpt‑4‑turbo` with the prompt “Generate a professional resume based on the following information”. The cost was roughly $0.02 per 1,000 tokens, which translates to about $0.05 per generated resume.
4. **Set the pricing** – I charged $5 per download. With a modest conversion rate of 2% from site visitors, a 10,000‑visitor month yields $100 in revenue while the API cost stays under $2.
5. **Automation** – a Zapier workflow copies each new request to a Supabase table, triggers the API, and writes the result back to the user’s session. No manual intervention is required after the initial setup.

**Result**: After two months the app generated $300 in recurring revenue, with a net profit of roughly $260 after API fees and Bubble’s $29 monthly plan.

## 3. Content farms: AI‑generated blog posts

I run a niche blog that publishes 500‑word articles on “AI tools for small businesses”. The workflow:

* **Keyword research** – I used Ahrefs (free trial) to pull 20 target keywords.
* **Prompt engineering** – each article starts with a prompt like “Write a 500‑word SEO‑optimized article about [keyword] for beginners, include H2 headings and a conclusion”.
* **Generation** – I call the OpenAI API with a temperature of 0.7, which costs about $0.03 per article.
* **Publishing** – a Make (Integromat) scenario posts the article to WordPress via the REST API, adds the SEO meta data, and schedules social shares.
* **Monetization** – the site earns $0.50 per 1,000 page views through display ads and $2 per click on affiliate links. With 30,000 monthly page views, the ad revenue is $15 and affiliate earnings $60, covering the API cost and delivering a net $30 monthly profit.

## 4. Digital product sales: AI‑generated ebooks

I created a 30‑page ebook titled “Automating Repetitive Tasks with Python”. The steps:

1. **Outline** – I drafted a 5‑point outline in Notion.
2. **Content generation** – I used a combination of ChatGPT for each section and a Python script that stitches the outputs together.
3. **Design** – I exported the text to a Canva template, which costs $12.99 per month; the ebook itself is a PDF.
4. **Listing** – I sold the PDF on Gumroad at $9.99. In the first month I sold 25 copies, generating $250 gross. After Gumroad’s 8.5% fee and the Canva subscription, the net profit was $210.

## 5. The honest limitation

All three models share a common trade‑off: **initial time investment**. Setting up the API calls, automations, and payment integrations can take several weeks of development and testing. If you need immediate cash flow, the upfront workload may feel prohibitive. Moreover, AI‑generated content can sometimes lack the depth that season
