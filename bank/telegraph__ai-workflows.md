# AI workflows

# How I Automate My Online Income With AI Workflows

I used to spend Sunday evenings rewriting the same product description for three different marketplaces. It took ninety minutes, and by the third version I was merely swapping adjectives and calling it new. Now a workflow does it in under two minutes, and I spend that time checking the output instead of typing it.

The system is not complicated. It runs on four pieces: a Google Sheet as the intake, Make.com as the connector, an LLM API for the writing, and Notion as the archive. I pay roughly £22 a month across the tools, and the setup took one afternoon.

Here is the exact sequence.

**Step 1: Trigger.**  
I paste raw product notes into a row in Google Sheet—product name, key features, price, and the target platform. Adding the row triggers a webhook to Make.com.

**Step 2: Routing.**  
Make.com reads the platform column and sends the row to one of three prompt templates: one for a marketplace listing, one for a social caption, and one for a newsletter blurb. Each template has hard constraints—character limits, tone rules, and a banned-words list.

**Step 3: Generation.**  
The scenario calls the OpenAI API with the chosen prompt. I set temperature to 0.7 so the copy stays consistent but not robotic. The model returns the text, which Make.com captures as a variable.

**Step 4: Storage and review.**  
The finished copy is pushed to a Notion database with the original input, the platform, and a status field set to “Needs Review.” I open Notion once a day, read the drafts, make small edits, and publish.

The whole chain handles about forty listings a month. What used to consume six hours now consumes forty minutes, mostly spent scanning for hallucinated features or off-brand phrasing.

One honest limitation: the workflow is only as good as the prompt and the source data. If my raw notes are vague, the AI fills the gaps with plausible-sounding nonsense. I still have to verify every claim before anything goes live.

For anyone starting this, I recommend beginning with a single repetition—one input, one output, one platform. Add branches only after the first version runs without errors for two weeks. The goal is not to remove yourself from the process; it is to stop retyping the same paragraph while the computer handles the structure.
