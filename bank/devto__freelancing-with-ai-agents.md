# Freelancing with AI agents

# Freelancing with AI Agents

I have turned my software development background into a freelance business that sells AI agents that handle repetitive writing and data‑processing tasks for clients. Below is the workflow I follow, the tools I use, the concrete numbers that shape my pricing, and the single trade‑off I manage every day.

## 1. Define a narrowly scoped problem  
I start by picking a single, repeatable task that consumes a lot of human time but can be expressed as a clear input‑output pair. A recent project involved writing product descriptions for Shopify stores. The client supplied a CSV of 200 SKUs, each with a short specification, and needed a 150‑word SEO‑friendly description for each.

## 2. Build the agent with LangChain  
I create a Python script that chains together three components:

1. **Prompt template** – a 5‑sentence structure that tells the model the tone, keyword requirements, and length.  
2. **LLM call** – I use `openai.gpt-3.5-turbo` via the OpenAI API. The request payload includes the prompt and the SKU text.  
3. **Post‑processing** – a simple regex cleans up stray characters and ensures the word count is within ±10.

The script runs locally during development and is wrapped in a Docker container for reproducible deployment.

## 3. Persist context with Pinecone  
For projects that require memory across multiple interactions, I store vector embeddings of each SKU in a Pinecone index. The index holds up to 10 000 vectors, and each vector costs roughly $0.0001 per storage month. This allows the agent to reference earlier parts of a conversation without re‑sending the entire context to the LLM, which keeps API usage low.

## 4. Deploy as a serverless endpoint  
I host the Docker image on Vercel’s serverless functions. The function receives an HTTP POST with the CSV file, triggers the LangChain pipeline, and streams the generated descriptions back to the client. The average cold‑start time is under 200 ms, and the function scales automatically to handle bursts of up to 10 concurrent requests.

## 5. Handle payments and invoicing  
I integrate Stripe Checkout to collect payment before the agent runs. The client uploads the CSV, confirms a price of $250 for the full set of 200 descriptions, and Stripe issues a receipt. My Stripe account shows a 2 % processing fee, which I incorporate into my rates.

## 6. Marketing and delivery  
I publish a short case study on dev.to that outlines the problem, the solution, and the results. The post includes:

- 30 descriptions generated in 2 hours (average 4 minutes per description).  
- 5 hours of manual writing saved for the client.  
- A final invoice of $250, paid within 24 hours.

The article receives steady organic traffic from developers looking for automation tools, and I also share screenshots on LinkedIn and Twitter without using any time‑bound language.

## 7. Honest limitation and trade‑off  
The primary limitation I manage is API cost. Each 1 000‑token request to the OpenAI model costs about $0.02. For a 200‑SKU batch, the token count averages 350 000, resulting in a $7.00 API bill. To keep expenses predictable, I cap daily requests at 200 and bill clients a flat fee that covers the anticipated cost, accepting a modest reduction in profit margin for high‑volume projects.

---

By following these concrete steps — narrow problem
