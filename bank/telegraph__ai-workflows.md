# AI workflows

# My Hands-On AI Workflow for Reliable Content Creation

I’ve built a repeatable AI workflow that lets me produce high‑quality articles without relying on fleeting trends or time‑bound references. The process is deliberately modular, so it works just as well months from now as it does today.

## 1. Define the Core Objective  
First, I write a one‑sentence statement of the article’s purpose. This keeps the prompt focused and prevents scope creep.  
*Example:* “Explain how small businesses can automate routine reporting using AI.”

## 2. Gather Reference Material  
I compile a folder of 10–15 evergreen sources: industry handbooks, official API documentation, and well‑known thought pieces.  
- **Tools:** Notion for clipping, Google Drive for storage, and a simple markdown index.  
- **Quantity:** 12 sources, each bookmarked with a keyword tag (e.g., “automation”, “reporting”).  

## 3. Choose the Model and Backend  
I test three models before settling on the one that balances cost and quality for my use case.  
| Model | Token Limit | Avg. Latency (ms) | Cost per 1k Tokens |
|-------|-------------|-------------------|--------------------|
| GPT‑4 | 8k | 150 | $0.03 |
| Claude 2 | 32k | 120 | $0.02 |
| Llama 2 70B (self‑hosted) | 4k | 80 | $0.00 (GPU expense) |

For this workflow I use Claude 2 via the Anthropic API because its 32k context lets me feed the entire reference set in a single request.

## 4. Prompt Engineering  
I structure the prompt in four sections:

1. **Context** – a brief summary of the article goal and a list of the most relevant source excerpts (max 2,000 tokens).  
2. **Constraints** – “Write 800 words, use a formal yet approachable tone, include exactly two bullet points, and avoid any mention of specific products.”  
3. **Execution Steps** – “First outline the main sections, then draft each section, and finally review for consistency.”  
4. **Output Format** – “Return a JSON object with keys `outline`, `draft`, and `review`.”

**Concrete numbers:**  
- I limit the context to 1,800 tokens to stay under the model’s token ceiling.  
- I request a maximum of 850 words to keep the response within the budget.

I run the prompt through a LangChain script that automatically tracks token usage and retries if the response exceeds the limit.

## 5. Post‑Processing  
After receiving the JSON, I:

- **Validate** the word count with a simple Python script (`len(draft.split())`).  
- **Edit** the draft for flow, inserting sub‑headings (`##`) and bolded key terms.  
- **Add** a concluding paragraph that restates the article’s core takeaway.  

I use the `pandas` library to keep a log of each article’s metrics: word count, token cost, and average latency.

## 6. Publishing Pipeline  
The final markdown file is pushed to a GitHub repository via a GitHub Action. The action:

1. Runs a linter (`markdownlint`) to enforce style.  
2. Generates a PDF using `pandoc`.  
3. Posts the PDF to a designated Slack channel for review.  

## 7. One Honest Limitation  
The biggest trade‑off I face is **cost versus latency**. Using the most capable model (GPT‑4) reduces the number of retries and yields higher quality drafts, but each request costs roughly 50 % more and adds ~30 ms to the average turnaround time. I mitigate this by caching frequently used source excerpts and re‑using the same prompt template, which keeps the token count low and the latency acceptable for most deadlines.

---

By following these concrete steps — clear objective definition, curated reference material, deliberate model selection, structured prompting, disciplined post‑processing, and an automated publishing pipeline — I can produce evergreen AI‑generated content that remains reliable regardless of when it is accessed.
