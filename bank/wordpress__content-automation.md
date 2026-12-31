# Content automation

# Automating Content Creation for WordPress

## My Workflow

I have built a repeatable system that turns a handful of keyword ideas into published WordPress posts without sacrificing quality. The process is broken into three phases: research, drafting, and publishing.

## Tools I Rely On

- **Keyword research**: Ahrefs (or the free version of Ubersuggest) – I extract 3–5 primary keywords and 2–3 long‑tail variations for each topic.  
- **Outline generator**: A simple Python script that pulls the keyword list from a CSV file and creates a structured outline with H2/H3 placeholders.  
- **Drafting engine**: OpenAI GPT‑4 via the “Chat” API. I feed the outline and specify a word‑count target (1,200 ± 100 words).  
- **Editing suite**: Grammarly Premium for grammar checks, and a custom “Readability” script that flags sentences longer than 25 words.  
- **Publishing**: WP Scheduled Posts plugin, which lets me set a future publish date and automatically assign categories and tags.

## Step‑by‑Step Process

1. **Collect keywords**  
   I run a keyword query and export the results to a CSV. For each primary keyword I add two long‑tail phrases, giving me a total of 9–12 target terms per topic.

2. **Generate an outline**  
   The Python script reads the CSV, creates a markdown file with a headline (H1) derived from the primary keyword, and inserts H2 sections for each keyword. I review the outline and adjust the order if needed.

3. **Create the draft**  
   I paste the outline into the GPT‑4 prompt, adding instructions such as “Include at least one statistic, one list, and a short personal anecdote.” The API returns a draft that is typically 1,200 words long. I set a word‑count guard to stop the generation early if the response exceeds the target.

4. **Edit and polish**  
   - Run Grammarly Premium; it flags an average of 8 issues per 1,000 words.  
   - My readability script highlights any sentence longer than 25 words; I rewrite those to keep the Flesch‑Kincaid score around 60.  
   - I insert an internal link to a related post (I keep a spreadsheet of link opportunities) and add a meta description of 150–160 characters.

5. **Publish**  
   I copy the final markdown into the WordPress editor, assign the pre‑selected categories and tags, and use the WP Scheduled Posts plugin to set the publish time. The plugin queues the post, so I can move on to the next piece without manual intervention.

## Concrete Results

- **Time efficiency**: Drafting time drops from roughly 4 hours (research + writing) to about 45 minutes (draft + light edit).  
- **Throughput**: In a single cycle I can publish five posts, each with a unique keyword focus.  
- **SEO impact**: By rotating primary keywords across posts, I maintain a diverse keyword portfolio without manual re‑optimization.

## Limitations and Trade‑off

The main limitation is the need for thorough human editing. Automated drafts can contain generic phrasing or factual inaccuracies that the AI generates based on patterns rather than verified sources. I must spend additional time fact‑checking statistics and ensuring the voice matches my personal brand, which adds roughly 15 % back to the total workload. This trade‑off is acceptable because the speed gain outweighs the extra edit time for my publishing schedule.
