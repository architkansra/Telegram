# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning repetitive client work into automated pipelines that run in the background. Below is the exact workflow I use, the tools I rely on, and the concrete results I see.

## 1. Identify the repetitive tasks  
I start by listing the three tasks that consume the most time for each client:  
- Drafting proposal outlines from brief emails  
- Pulling data from CRM entries into a summary report  
- Scheduling follow‑up calls and sending reminder emails  

## 2. Choose the automation stack  
- **Prompt engineering:** I write a prompt template that extracts the required fields (client name, project scope, deadline) from the email body.  
- **Framework:** I use **LangChain** to chain the prompt with a lightweight LLM (OpenAI’s ChatGPT API).  
- **Orchestration:** For the no‑code side I employ **Make.com** (formerly Integromat) to connect the LLM output to a Google Sheet and to trigger email actions via **Gmail API**.  
- **Data store:** All client details live in a **Notion** database that the Make scenario reads from and writes updates to.

## 3. Build the workflow – step‑by‑step  
1. **Trigger:** A new email arrives in a dedicated Gmail label.  
2. **Extract:** The Make scenario reads the email, sends the text to the LangChain agent, which returns a JSON object with the extracted fields.  
3. **Update:** The JSON is written to the Notion database, automatically populating the proposal template.  
4. **Notify:** An email draft is generated, placed in a Gmail drafts folder, and a Slack notification is sent to my team.  
5. **Bill:** I track the hours saved in a separate spreadsheet; the total saved time is invoiced to the client as a “automation fee.”

## 4. Concrete results  
- Drafting a proposal now takes **45 minutes** instead of **4 hours**, a **85 % reduction**.  
- The data‑summary step, which previously required **2 hours** of manual copy‑pasting, is completed in **5 minutes**.  
- I bill an additional **$250 per month** for the automation service, while my own hourly workload drops by roughly **10 hours**.

## 5. Honest limitation / trade‑off  
The biggest trade‑off is the **initial setup time**. Building the first end‑to‑end scenario required about **30 hours** of development and testing before I could bill for it. During that period my billable hours decreased, but the subsequent automation saves **over 10 hours each month**, quickly offsetting the upfront effort.

---

By following these concrete steps and using the listed tools, freelancers can embed AI agents into their service offerings without needing to be a full‑stack developer. The focus stays on identifying repeatable tasks, wiring them through a reliable automation platform, and billing the time saved. The process is repeatable for any niche, and the only real constraint is the time you invest upfront to design the pipeline.
