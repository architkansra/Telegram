# Content automation

## Automating Content Creation for WordPress: A Practical Guide

I have built a reliable pipeline that turns keyword clusters into publishable posts with minimal manual effort.  

**Step 1 – Define topic clusters**  
I use Ahrefs to identify high‑volume, low‑competition keywords and group them into thematic clusters. For each cluster I create a brief brief that outlines target word count (typically 1,200 words) and primary and secondary keywords.

**Step 2 – Draft with an LLM API**  
I send the brief to the OpenAI API using a custom prompt template that includes the primary keyword, a requested heading structure (H1, H2, H3), and a tone guide. The API returns a first draft that I review in about 15 minutes per article. In my experience the API produces roughly 5 articles per hour, which translates to a 70 % reduction in manual writing time compared with starting from scratch.

**Step 3 – SEO and readability checks**  
After the draft is generated, I run the text through the Yoast SEO plugin and the Hemingway App. These tools flag keyword density, meta description length, and readability scores. I adjust the draft to meet Yoast’s green status, which typically takes another 10 minutes.

**Step 4 – Publish via WP‑CLI**  
I use the WP‑CLI command `wp post create` to push the final article to the WordPress site. The command accepts a JSON file containing the title, content, excerpt, and taxonomy data. By automating this step I can publish a post in under a minute, eliminating the need to log into the admin dashboard.

**Step 5 – Schedule and monitor**  
I set the post status to “scheduled” with a future timestamp using the same WP‑CLI command. A simple Zapier workflow then notifies me via Slack when the post goes live, allowing me to track performance without manual checks.

**Concrete numbers I see**  
- 5 articles generated per hour with the LLM API  
- 70 % reduction in writing time per article  
- 30 minutes spent on prompt engineering and review per article  
- 1 minute to publish via WP‑CLI  

**Limitation / trade‑off**  
The main trade‑off is that automated drafts often lack nuanced brand voice and proprietary anecdotes. While the LLM can mimic tone, it may miss subtle stylistic cues that only a human writer can consistently reproduce, so I still spend time editing for brand alignment.

Overall, this automation framework lets me maintain a steady flow of SEO‑optimized content without sacrificing quality, and it scales easily as keyword volume grows.
