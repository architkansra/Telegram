# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents after noticing that repetitive client tasks ate up a large portion of my work week. By automating the workflow, I was able to take on more projects without sacrificing quality.

## Choosing the right tools  
I built my pipeline using three core tools:  

- **OpenAI API** for language generation, which I access through a simple Python script.  
- **LangChain** to chain multiple prompts together, allowing me to handle tasks such as drafting emails, summarizing documents, and generating code snippets.  
- **Make.com** (formerly Integromat) to orchestrate the entire flow, moving data between my client intake form in Google Forms, the AI processing step, and the final delivery via email.

## Defining the tasks  
I identified three categories that were prime candidates for automation:  

1. **Content creation** – I set up a prompt that takes a brief outline and produces a 500‑word article in the client’s preferred tone. The output is then reviewed in Grammarly before delivery.  
2. **Data extraction** – Using the OpenAI API together with a custom prompt, I extract key metrics from PDF reports and populate a Notion database automatically.  
3. **Client communication** – I built a template that the AI fills with personalized updates, then sends the email through Gmail using the Make.com webhook.

## Concrete results  
Since implementing the pipeline, I have seen measurable improvements:  

- **Turnaround time** dropped from an average of ten days to three days per project.  
- **Weekly time savings** amount to roughly fifteen hours, which I reallocate to higher‑value activities such as strategy consulting.  
- **Monthly revenue** increased by about twenty percent because I could accept more clients without extending my work hours.  

The specific numbers are:  

- **$30 per hour** average billable rate.  
- **120 tasks** processed per month across all clients.  
- **$1,800** additional income attributed directly to the efficiency gains.

## Step‑by‑step workflow  
1. **Client intake** – A Google Form captures the project brief, which feeds into a Make.com scenario.  
2. **Prompt engineering** – I write a concise prompt that instructs the AI on the required output format, tone, and any specific constraints.  
3. **API call** – The Python script sends the prompt to the OpenAI API, receives the response, and stores it in a temporary file.  
4. **Post‑processing** – I run the output through a spell‑check tool and, when needed, manually adjust the content to ensure accuracy.  
5. **Delivery** – Make.com triggers an email via Gmail, attaching the final file or embedding the text, and logs the completion in Notion.  

## One honest limitation  
The main trade‑off I have encountered is the need for ongoing prompt refinement. AI agents can misinterpret subtle client requirements, especially when the brief contains ambiguous language. In those cases, I must spend additional time reviewing and correcting the output, which can offset some of the time saved. This limitation means that the automation is not fully hands‑off and requires a commitment to continuous improvement.

## Maintaining the system  
To keep the pipeline reliable, I schedule a weekly review of the prompts and the Make.com scenarios. During these sessions I:  

- Check the error logs for failed API calls.  
- Update the prompts based on client feedback.  
- Adjust the data mapping in Notion to accommodate new fields.  

These maintenance steps ensure that the system remains robust even as client needs evolve.

## Final thoughts  
Freelancing with AI agents has turned a traditionally
