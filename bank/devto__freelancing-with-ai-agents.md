# Freelancing with AI agents

# Freelancing with AI Agents

I have been offering AI‑driven freelance services for the past few years, building a reliable pipeline that blends prompt engineering, automation, and human oversight. Below is the exact workflow I use, the tools I rely on, and the numbers that keep the business sustainable.

## 1. Choose a lightweight agent framework  
I start with **LangChain 0.2.5** because it lets me stitch together LLM calls, memory, and external tools without a heavyweight runtime. The library’s modular design means I can swap the underlying model (GPT‑4, Claude, Llama 3) depending on the client’s budget and quality requirements.

## 2. Define a concrete service  
My most common offering is **automated blog post generation** for niche websites. The scope is fixed:  
- Input: target keyword and desired word count (e.g., 800 words).  
- Output: a fully formatted Markdown article with headings, bullet points, and a brief intro.  

Other services I maintain include **data extraction from PDFs** and **code review for small JavaScript functions**, each with its own input‑output contract.

## 3. Build and test prompts  
I create a prompt template that includes:  
1. A clear role description (“You are a seasoned SEO content writer”).  
2. Structured instructions (“Write a 800‑word article that includes the keyword in the first 100 words and in at least three subheadings”).  
3. Output constraints (“Return only the Markdown body, no extra commentary”).  

I run a spreadsheet of 30 sample keywords, feed each to the agent, and record the word count and SEO score (using a free SERP checker). This iterative test yields a **95 % compliance rate** on the first pass, reducing revision cycles.

## 4. Set pricing based on cost and value  
- **Word‑based rate:** $0.12 per word. For an 800‑word article, the base price is $96.  
- **Flat‑fee option:** $110 for articles up to 1,000 words, covering research time.  
- **Hourly rate for custom tasks:** $35 per hour, tracked with Toggl.  

These rates ensure that after deducting API costs (approximately $0.02 per 1,000 tokens) and a 15 % platform fee, my net profit margin stays around **30 %**.

## 5. Automate delivery  
I use **n8n** to trigger the LangChain agent via a webhook, capture the Markdown output, and automatically email it to the client through Gmail’s API. The entire flow takes under 30 seconds from request to delivery.

## 6. Quality control  
Even though the agent produces high‑quality drafts, I perform a **single manual review step**:  
- Run a spell‑check with **LanguageTool**.  
- Verify keyword placement with a quick SEO audit.  

This step adds roughly 5 minutes per article but catches the occasional tonal mismatch.

## 7. Marketplace presence  
I list the service on **Upwork** under the “Content Creation” category, using a gig title that reads “AI‑Generated SEO Blog Posts – 800 Words in 30 Minutes”. The profile includes a short video demo showing the n8n workflow, which boosts conversion rates by about **12 %** compared to text‑only descriptions.

## 8. One honest limitation  
The biggest trade‑off is **creative nuance**. The agent can follow explicit structural rules, but it sometimes misses subtle brand voice cues or humor that a human writer would instinctively embed. When a client requests a “playful tone”, I need to spend extra time tweaking the prompt or adding a short revision pass, which can increase the total time spent by up to **20 %**.

---

By keeping the service definition tight, automating the execution loop, and pricing transparently, I can take on multiple
