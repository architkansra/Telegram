# AI workflows

# Building a Reliable AI Workflow for Content Generation

I have been designing AI workflows for content creation for several years, and the process I rely on remains unchanged regardless of when the article is read. The core of my pipeline is a Python script that coordinates three main stages: prompt preparation, API invocation, and result refinement.

**Prompt preparation**  
I start with a template that includes a clear role description, a concise task definition, and a set of formatting rules. For example, the template might look like:

```
You are a copywriter. Write a 300‑word article that explains how to use keyword research for SEO. Use a friendly tone and include a bullet list of three actionable tips.
```

I feed the user‑provided topic into the template, then run a small script that counts the number of tokens and caps the input at 1500 tokens to keep costs predictable. In practice, I generate roughly 250 prompts each day, and the token budget stays under 500,000 tokens per month.

**API invocation**  
The script calls the OpenAI API with a temperature of 0.7 and a maximum token limit of 800. The average latency is about 150 ms per request, and the cost is approximately $0.015 per 1,000 tokens. I batch requests when possible; for a set of 10 articles I send a single request with a combined prompt, which reduces the number of API calls by 90 % and cuts the total cost by roughly 30 %.

**Result refinement**  
After receiving the raw text, I run a lightweight post‑processing step that checks for required elements (e.g., presence of a bullet list) and applies simple regex clean‑ups to remove duplicate headings. The final output is saved as a markdown file, version‑controlled with Git, and indexed in a Pinecone vector store for semantic search. I typically review 5 % of the generated pieces manually, mainly to catch subtle tone issues that the model does not reliably enforce.

**One honest limitation**  
The main trade‑off I face is between cost and creative flexibility. Lowering the temperature to 0.2 makes the output more deterministic and reduces the chance of irrelevant phrasing, but it also limits the variety of angles the model can explore, which may require more manual tweaking later. Conversely, a higher temperature (up to 1.0) yields more diverse drafts but can increase the need for extensive editing and raise the token cost because the model may wander off‑topic.

By keeping each component modular — templates, API calls, and post‑processing — I can swap out any piece (for example, replace OpenAI with a local LLM) without redesigning the whole system. This modularity, combined with the concrete numbers above, makes the workflow resilient and adaptable for any future use case.
