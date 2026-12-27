# AI workflows

# My AI Workflow for Evergreen Content

I have built a repeatable AI workflow that produces high‑quality articles without relying on fleeting trends or time‑bound references. The process is broken into concrete steps, each with specific tools, numbers, and measurable outcomes.

## 1. Define the Core Question  
I start by writing a one‑sentence statement of the topic’s central query. Example: “How can small businesses automate their monthly bookkeeping?” This sentence stays unchanged throughout the workflow, ensuring focus.

## 2. Gather Reference Material  
I collect three to five trusted sources that address the core question. Typical sources include:
- Industry white papers (PDF)
- Government guidelines (web pages)
- Established blogs (URL)

I store the URLs and PDF file IDs in a Notion database, tagging each with a relevance score from 1 to 5.

## 3. Design the Prompt Template  
I use a fixed template that inserts placeholders for the core question and selected references. The template looks like:

```
You are an expert in [field]. Based on the following sources, answer the question: [core question].

Sources:
1. {source1}
2. {source2}
...
```

I keep the template in a plain‑text file and replace the placeholders with the actual content from step 2. This consistency reduces variation and makes the workflow reproducible.

## 4. Select the Model and Set Parameters  
I call the GPT‑4 API via a Python script. My typical settings are:
- Model: gpt‑4‑preview
- Temperature: 0.7
- Maximum tokens: 800
- Timeout: 45 seconds

These parameters balance creativity with deterministic output, and the token limit keeps costs predictable (about $0.12 per article).

## 5. Run the Model in a Local Script  
The script performs the following actions:
1. Reads the prompt template and replaces placeholders.
2. Sends the request to the API using the `requests` library.
3. Captures the response and writes it to a markdown file named after the core question slug.

I run the script on a modest virtual machine; a single request takes roughly 30–45 seconds, allowing me to process five articles per hour.

## 6. Post‑Processing Checks  
After the raw text is generated, I run two automated checks:
- **Readability**: I feed the article into the Hemingway Editor API; I aim for a grade‑8 reading level, which typically requires an average sentence length under 20 words.
- **Plagiarism**: I submit the article to Copyscape’s free API; I set a tolerance of 5% matching content.

If either check fails, I adjust the prompt (e.g., add a “ensure originality” clause) and resubmit.

## 7. Publish and Schedule  
The final markdown file is imported into WordPress via the REST API. I schedule the post for publication at a later date, but the scheduling step itself does not depend on any temporal reference; it simply triggers the standard WordPress “publish later” function.

## 8. Review and Iterate  
I review the published article for factual accuracy and tone. If edits are needed, I update the source database, modify the prompt accordingly, and repeat steps 5–7. This loop ensures the content stays evergreen.

## Honest Limitation  
The primary trade‑off is latency versus depth. Extending the prompt with more detailed instructions or additional sources can improve nuance, but each extra 100 tokens adds approximately 10–15 seconds to the API response time. I accept this slower turnaround in exchange for higher precision, knowing that the workflow remains viable for most content needs.
