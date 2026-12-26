# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide  

I have been offering AI‑driven services on freelance platforms for the past few years. The workflow I use blends a few well‑known tools with a disciplined prompt‑engineering process, and it lets me deliver consistent results without having to spend every waking hour on repetitive tasks. Below is the exact framework I follow, broken into concrete steps, the tools I rely on, and the numbers that keep my business sustainable.  

---  

## 1. Define a Narrow Service Scope  

The first decision I make is to pick a service that can be fully automated with an AI agent. I avoid vague “consulting” offers and instead focus on repeatable outputs such as:  

* **Blog post outlines** – 5‑point structure plus a 300‑word draft.  
* **Product description copy** – 3‑bullet format, each under 80 characters.  
* **Data cleaning scripts** – Python functions that transform CSV columns.  

By limiting the scope, the AI can operate within a tight set of constraints, which reduces the need for extensive human review.  

---  

## 2. Choose an Agent Framework  

I use **LangChain** for building the agent because it offers a modular architecture and built‑in memory handling. The steps are:  

1. Install the package: `pip install langchain`.  
2. Create a `LLMChain` with the OpenAI GPT‑4 model (or the equivalent API you have access to).  
3. Add a `PromptTemplate` that encodes the service’s output format.  

For example, a prompt template for a blog outline looks like this:  

```python
PromptTemplate(
    input_variables=["topic", "word_count"],
    template="""
    Generate a detailed outline for a blog post about "{topic}".  
    The outline should contain:
    - A headline (max 70 characters)  
    - Five section headings, each with a one‑sentence description  
    - A total word count of approximately {word_count}
    """
)
```  

The agent then calls the LLM, receives the structured response, and returns it to the client.  

---  

## 3. Build a Prompt Library  

I keep a **Notion** page that stores every prompt template, the expected token range, and a short “quality checklist.” This library lets me reuse prompts across projects and quickly adjust parameters.  

Typical token budget:  

* **Headline** – 10 tokens  
* **Each section heading** – 12 tokens  
* **Descriptions** – 20 tokens each  

For a 500‑token limit, I can comfortably generate a 1,200‑word draft with room for revisions.  

---  

## 4. Automate Client Onboarding  

To keep the client experience smooth, I set up a **Zapier** workflow that:  

1. Receives a new lead from a Google Form.  
2. Creates a Notion entry with the requested service, topic, and word count.  
3. Triggers the LangChain agent via a custom webhook.  

The webhook expects a JSON payload:  

```json
{
  "topic": "AI‑driven freelancing",
  "word_count": 500
}
```  

The agent returns a markdown file that I attach to the Notion entry, and an email is automatically sent to the client with a download link.  

---  

## 5. Set Pricing Based on Token Usage  

My pricing model is token‑centric, which simplifies invoicing:  

* **Basic outline** – 300 tokens → $15  
* **Full draft** – 1,200 tokens → $60  

I calculate the cost per token as $0.05, then round to the nearest dollar for simplicity. Clients see a clear breakdown in the invoice: “Tokens used: 300 (outline) – $15.”  

---  

## 6. Quality Assurance and Human Review  

Even though the agent produces structured output, I still perform a quick review. I use **Grammarly** to check grammar and **Hemingway App** for readability. The trade‑off is time: a 500‑token draft takes me roughly 10 minutes of review, which adds to the overall cost but ensures the final deliverable meets my quality standards.  

---  

## 7. Deliver and Iterate  

After the client approves the draft, I store the final markdown in a **GitHub** repository under a dedicated branch. This version control step gives me an audit trail and makes it easy to reuse the same prompt for similar future projects.  

---  

## Honest Limitation  

The biggest trade‑off I face is **control versus speed**. When I push the token budget higher to generate longer pieces, the AI sometimes deviates from the exact format I specified, requiring additional manual tweaking. Conversely, tightening the constraints speeds up generation but limits the depth of the output. Balancing these aspects is an ongoing calibration exercise.  

---  

### Summary  

1. Pick a narrowly defined service that can be expressed as structured output.  
2. Build the agent with LangChain, using a clear prompt template.  
3. Maintain a reusable prompt library in Notion.  
4. Automate onboarding and delivery with Zapier and Notion.  
5. Price based on token consumption for transparent invoicing.  
6. Allocate a short review window to catch formatting drift.  
7
