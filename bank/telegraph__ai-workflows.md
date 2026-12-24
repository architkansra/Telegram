# AI workflows

# How I Built an AI Workflow That Writes and Publishes Client Content

I spend Monday mornings staring at a blank Google Doc while a client deadline looms. That changed when I stopped writing every draft by hand and started routing the work through an AI workflow.

Here is the exact setup I use, the tools I pay for, and the numbers I track.

## The workflow in three steps

**Step 1: Capture the brief.**  
I keep a Google Sheet with one row per assignment. Columns include client name, target keyword, word count, tone, and a link to the source material. When I mark a row as "ready," it triggers the automation.

**Step 2: Generate the draft.**  
I use Make (formerly Integromat) to watch that sheet. When a new row is flagged, Make sends the brief to a large-language-model API with a strict system prompt: write in the client's voice, hit the requested word count, avoid filler phrases, and cite the source material where relevant. The API returns a draft, which Make drops into a shared Google Doc.

**Step 3: Human review and publish.**  
I open the doc, verify facts, replace any generic examples with one specific case study from the client's actual work, and run it through Grammarly for a final pass. Then I push it to WordPress via the API. Total human time per article: about 20 minutes.

## The stack and the cost

- **Google Sheets:** brief intake and status tracking  
- **Make:** workflow automation between apps  
- **Large-language-model API:** draft generation  
- **Grammarly:** grammar and tone check  
- **WordPress API:** publishing  

I spend roughly $40 per month across API calls and platform subscriptions. Before this setup, I was paying a freelance writer $75 per article. At eight articles per month, the workflow saves me about $560 monthly in writer fees, not counting my own time.

## The honest trade-off

The workflow is fast, but it cannot do original reporting. It summarizes what already exists; it cannot interview a source, visit a location, or uncover a new angle. If I publish the raw output without adding a real-world example or a client-specific detail, the content reads as generic and clients notice. The system handles structure and grammar, but the human edit is what makes the piece worth paying for.

If you are considering this, start with one repeatable content type—blog posts, product descriptions, or newsletter issues—before you try to automate everything. A narrow workflow that works is better than a broad one that breaks.
