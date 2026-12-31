# AI workflows

# My AI Workflow for Reliable Content Creation

I have built a repeatable AI workflow that lets me produce high‑quality articles without relying on fleeting trends or time‑bound references. The process is anchored in concrete tools, measurable steps, and a clear trade‑off that keeps the system honest.

## 1. Outline the structure in Notion  
I start by creating a short outline in Notion. I use headings, bullet points, and a word‑count target (typically 1,200–1,500 words). This gives me a scaffold that can be reused for any topic.

## 2. Draft prompts with a Python script  
I write the prompt in a plain‑text file and feed it to a small Python script that adds the necessary context, such as the desired tone, keyword density, and formatting rules. The script also checks token limits against the API’s 4,000‑token ceiling, preventing truncation.

```python
import openai

client = openai.OpenAI(api_key="YOUR_API_KEY")
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=3500,
    temperature=0.7,
    top_p=0.9
)
```

## 3. Generate the draft via the API  
The API call returns the raw draft in under a second for a 1,200‑word piece. I store the response in a Markdown file named after the outline’s title.

## 4. Edit with Grammarly and Hemingway  
I paste the draft into Grammarly (free tier) to catch grammar and style issues, then run it through Hemingway App to ensure readability (target grade level 8–9). These tools flag specific sentences, allowing me to make precise edits rather than vague rewrites.

## 5. Insert citations and references  
I use Zotero to manage sources. When a claim needs backing, I attach a citation key; Zotero generates the reference string automatically, keeping the bibliography consistent.

## 6. Publish to WordPress  
Finally, I copy the Markdown into WordPress’s block editor, where the formatting translates cleanly. I schedule the post using the platform’s built‑in publishing feature, which releases the article without manual intervention.

## Honest limitation  
The main trade‑off is cost versus control. Each API call incurs a per‑token fee, so extensive testing and revision can add up. To mitigate this, I limit the number of regeneration cycles and rely on the initial prompt’s precision, accepting occasional minor phrasing quirks in exchange for lower expenses.
