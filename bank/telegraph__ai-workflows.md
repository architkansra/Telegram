# AI workflows

# How I Run an AI Content Workflow Without Touching Each Piece

I used to copy every article I wrote into five different formats by hand. It took hours, and half the time I forgot to post somewhere. Now I have a workflow that takes one finished draft and turns it into a newsletter, three social posts, a short-video script, and a search-optimized summary—without me opening each platform.

Here is the exact setup I use.

## The stack

- **Trigger:** Google Sheets. I add one row with the article title, URL, and target audience.
- **Automation engine:** n8n. It watches the sheet and moves data between tools.
- **Research:** Perplexity API. It pulls three supporting facts or statistics for the topic.
- **Writing:** OpenAI GPT-4 API. I use one prompt for the long-form rewrite and separate prompts for each platform.
- **Storage:** Notion. Every output lands in a database with status, platform, and publish date fields.
- **Notification:** Gmail. I get one email when the batch is complete.

## The workflow, step by step

**Step 1: Capture.**  
I paste the article link into a Google Sheet row. The sheet has four columns: title, URL, audience, and status. I set status to "pending."

**Step 2: Research enrichment.**  
n8n sends the title to Perplexity with this instruction: "Find three verifiable facts or statistics related to this topic. Return them as a bulleted list with sources." The response gets saved back to the sheet.

**Step 3: Draft generation.**  
The sheet row, now enriched with facts, goes to the OpenAI API. I run four prompts in parallel:
1. Rewrite the article as a 400-word newsletter with a personal opening and one call to action.
2. Write a LinkedIn post: hook in under 10 words, two short paragraphs, one line break between each.
3. Write an X thread: five tweets, each under 280 characters, no hashtags.
4. Write a 60-second short-video script: visual direction on the left, spoken copy on the right.

**Step 4: Distribution prep.**  
n8n writes each output to a separate Notion page inside a database called "Content Pipeline." I tag each page with the platform and set the status to "ready for review."

**Step 5: Review and publish.**  
I open Notion once a day, read the four outputs, make small edits, and copy them into the actual platforms. The whole batch takes about 12 minutes from sheet row to finished drafts.

## Numbers that matter

- Setup time: about 90 minutes the first time, including API keys and n8n nodes.
- Ongoing cost: roughly $18 to $25 per month across Perplexity, OpenAI, and n8n cloud, depending on volume.
- Time saved: approximately three hours per article compared to manual repurposing.
- Error rate: roughly one in ten outputs needs a factual correction before publishing.

## The honest limitation

Automation does not remove the need for human judgment. The AI drafts are structurally sound but often sound generic or miss nuance, and they occasionally confidently state a wrong date or figure. I never publish anything directly from the workflow without reading it first. The trade-off is that I save production time but still spend editing time; the workflow multiplies output, it does not replace taste or accountability.

If you are building this yourself, start with one platform only. Get a single article moving from Google Sheets to Notion before you add social posts or video scripts. A broken automation with five outputs is worse than a manual process with one.
