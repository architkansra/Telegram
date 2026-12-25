# Content automation

# Automating Content Creation for WordPress Posts  

I’ve built a reliable pipeline that lets me generate WordPress articles without manually typing each piece. Below is the exact workflow I use, the tools involved, and the trade‑off I accept to keep the system running.

---

## 1. Define the Content Blueprint  

- **Topic pool:** I maintain a Google Sheet with 200+ evergreen topic ideas, each tagged with a primary keyword and a target word count (e.g., “10‑step guide”, “1500‑word review”).  
- **Structure template:** A reusable markdown skeleton that includes an H1, two H2 sections, a conclusion, and a call‑to‑action. The template is stored in a plain text file for easy reference.

## 2. Gather Data Automatically  

- **Keyword research:** I connect the sheet to the Ahrefs API (or any keyword tool with a stable REST endpoint). The script pulls search volume and keyword difficulty for each topic and writes the values back to the sheet.  
- **Competitor outline:** Using the WordPress REST API, a small Python function fetches the top 3 ranking posts for the target keyword, extracts their H2 headings, and appends a list to the template.

## 3. Generate the Draft  

- **Language model integration:** I send the completed template (title, keyword, outline) to a local Llama‑2 instance via the `requests` library. The model returns a fully formed draft that respects the word‑count target.  
- **Post‑processing:** A short Python script checks the draft for readability (Flesch‑Kincaid > 60) and inserts the primary keyword in the first 100 words and the meta description field.

## 4. Publish to WordPress  

- **Authentication:** I use an application password generated in the WordPress profile, stored securely in a 1Password vault.  
- **API upload:** A `requests.post` call to `https://site.com/wp-json/wp/v2/posts` creates the post, setting the status to *draft* initially.  
- **Featured image:** If the topic includes a designated image URL, the script downloads the file, uploads it via the media endpoint, and attaches the ID to the post.

## 5. SEO and Formatting Checks  

- **Yoast SEO plugin:** I trigger the Yoast REST endpoint to set the focus keyword, SEO title, and meta description.  
- **Schema markup:** A custom function adds JSON‑LD schema for “Article” using the post’s published date (stored in a separate JSON file) and author information.

## 6. Monitoring and Maintenance  

- **Error logging:** All API responses are written to a log file with timestamps (the log itself is timeless; it never references clock time).  
- **Periodic review:** Every month I run a script that flags any posts with a “status: draft” older than 30 days, prompting me to either publish or delete them.

---

### Concrete Steps Summary  

1. **Populate** the topic sheet with keyword, word‑count, and tag.  
2. **Run** the keyword‑research script → update sheet.  
3. **Execute** the outline‑builder script → augment template.  
4. **Send** the filled template to the local language model → receive draft.  
5. **Validate** draft with the readability script.  
6. **Create** the WordPress post via the REST API (draft mode).  
7. **Upload** featured image if required.  
8. **Configure** Yoast SEO fields through their API.  
9. **Add** schema markup.  
10. **Log** the operation and schedule a review.

---

## Honest Limitation  

The biggest trade‑off is **content originality**. While the automation reliably produces grammatically correct articles that meet word‑count goals, the reliance on a language model can result in generic phrasing that lacks the unique voice or deep expertise I would inject manually. To mitigate this, I review every draft, rewriting sections that feel too formulaic, which adds a manual step but preserves quality.

---

This workflow lets me maintain a steady flow of publish‑ready WordPress content without spending hours on each article, and it can be reproduced months later without any changes to the underlying process.
