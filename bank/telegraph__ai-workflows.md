# AI workflows

# My AI Workflow for Client Content Production

I used to spend four hours writing a single 800-word blog post for a client. Now I spend forty-five minutes. The difference is not a better writing habit. It is a repeatable AI workflow I built inside Make, Airtable, and the OpenAI API.

Here is how it works, step by step.

**Step 1: Capture the brief**  
When a client sends a request, I log it in an Airtable base. The record includes the target keyword, word count, tone of voice, and three competitor URLs. This structured input is what makes the rest of the pipeline possible. Unstructured emails or Slack messages break automation, so I insist every job starts in the database.

**Step 2: Pull research context**  
A Make scenario watches the Airtable base. When a new record appears, it sends the competitor URLs to a scraping module, then feeds the extracted text into an LLM with a prompt that asks for five key facts, two statistics, and one counter-argument. I do not let the model browse the live web during this step. I give it the text I have already collected, which cuts down on hallucinated sources.

**Step 3: Generate the outline**  
The research summary goes back to Airtable, where a second automation triggers an outline in Claude. My prompt specifies H2 headings, a target reading level of grade eight, and a required call-to-action at the end. I review the outline in under two minutes and either approve it or request one revision. Without this gate, the draft stage drifts off-topic.

**Step 4: Draft section by section**  
Instead of asking for a full article in one prompt, I loop through each H2 heading. The system sends the heading, the research facts, and the brand voice guidelines to the OpenAI API, asking for 150 to 200 words per section. Section-by-section generation keeps the tone consistent and makes it easier to spot where the model is repeating itself. A full 800-word draft usually costs me about twelve cents in API fees.

**Step 5: Human edit pass**  
I paste the draft into Google Docs and run three checks: fact-check any statistic against the source text, rewrite the introduction in my own words, and cut transitional phrases like “in today’s digital landscape.” This edit takes fifteen minutes. I never publish raw AI output. The model is a draftsman; I am the editor.

**Step 6: Push to CMS**  
Once the document is marked ready in Airtable, Make creates a WordPress post, sets the category, and schedules it. I still write the meta description manually because automated versions tend to be generic.

**The trade-off**  
This system works best for informational content—how-to guides, listicles, and product roundups. It struggles with original reporting, interviews, or anything that requires a strong personal anecdote. If a client needs a voice that sounds like a specific founder, I spend more time editing than I save in drafting.

If you want to copy this, start with one repeatable content type, build the Airtable base first, and add automations one module at a time. A broken workflow is slower than writing by hand.
