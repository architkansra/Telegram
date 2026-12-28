# Freelancing with AI agents

# Freelancing with AI Agents

I work as a freelancer using AI agents to deliver client projects. Below is the exact workflow I follow, the tools I rely on, the numbers that keep my business viable, and the honest limitation that shapes every engagement.

## Choosing the Model and Cost Structure  

I select a large language model that balances quality and price. For most technical writing tasks I use OpenAI’s GPT‑4, which costs about $0.02 per 1,000 tokens. For shorter, less demanding jobs I switch to Anthropic’s Claude, priced at $0.002 per 1,000 tokens. Open‑source options such as Llama 2 are free to run locally, but they require GPU resources that I avoid for client work.

## Building the Prompt Template  

I craft a prompt that stays consistent across jobs. An example for a blog post:

```
You are a technical writer. Summarize the following article in 300 words, using a conversational tone. Include a headline, three sub‑headings, and a concluding paragraph. Do not add information that is not present in the source.
```

I store this template in a Notion page, version it in GitHub, and retrieve it programmatically with LangChain.

## Ingestion and Pre‑Processing  

1. **Source capture** – I use BeautifulSoup to scrape a URL or a PDF, then extract the main body text.  
2. **Chunking** – The text is split into 500‑token slices using LangChain’s `TokenTextSplitter`.  
3. **Metadata** – Each slice gets a metadata tag (source URL, section name) for traceability.

## Generation Loop  

For each chunk I call the LLM with the prompt template. I set a maximum token limit of 2,000 per request to keep costs predictable. After generation I run a validation script that checks:

- Word count (target 300 ± 20)  
- Presence of required sub‑headings  
- No hallucinated facts (matched against the source via a simple keyword search)

If a slice fails validation I regenerate it once; on a second failure I flag the job for human review.

## Post‑Processing and Delivery  

The AI output is passed through a tidy‑up script that:

- Removes duplicate headings  
- Applies a consistent markdown style  
- Inserts a brief author bio (pre‑written by me)

The final file is exported as a Google Doc via the Google Docs API and emailed to the client. Invoices are generated automatically with Stripe, using the token‑based cost plus a flat $10 setup fee for each project.

## Pricing Example  

A typical blog post request consumes 4,500 tokens.  
- API fee: 4.5 × $0.02 = $0.09  
- My time: 2 hours × $50 = $100  
- Setup fee: $10  

Total billed to the client: $110.09  

This structure lets me quote a clear price up front while covering both API expense and my labor.

## Tools I Rely On  

- **LangChain** – orchestrates prompt handling, text splitting, and API calls.  
- **OpenAI API** – primary LLM provider.  
- **Notion** – tracks project status, client communication, and prompt versions.  
- **GitHub** – stores prompt files and version‑controls the validation scripts.  
- **Zapier** – automates the handoff from generation to Google Docs and Stripe invoicing.  
- **BeautifulSoup** – extracts clean text
