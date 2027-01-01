# AI workflows

# How I Built an AI Workflow That Runs While I Sleep

I stopped manually drafting outreach emails after I built my first AI workflow. It was not a magic button. It was a chain of tools where the output of one step became the input of the next, with an AI model handling the judgment calls I used to make myself.

Here is how I set it up, what it costs, and where it falls short.

## The Stack I Use

I keep the tool list short so the workflow does not break when one service changes its pricing.

- **Make.com** (formerly Integromat): the visual automation layer. I use the paid plan at $9 per month, which gives me 10,000 operations. The free tier caps at 1,000 operations per month, which is enough to test but not enough to run a content system.
- **Airtable**: the database where I store topics, product URLs, and status flags. The free plan works for a single workflow; I pay $20 per month because I track more than 1,200 records.
- **OpenAI API**: the writing engine. I use GPT-4o-mini for drafting and GPT-4o for final editing. I budget $30 to $50 per month for API usage at my current volume.
- **Perplexity API**: the research layer. It fetches current information and cites sources, which I feed into the writer so the output is not just generic hallucination.
- **Gmail** and **Google Docs**: the delivery points. Drafts land in Gmail for my approval; finished pieces save to a folder in Google Docs.

## The Workflow, Step by Step

I run a content repurposing workflow that turns a single product URL into an email, a social post, and a short blog summary.

**Step 1: Trigger.**  
I paste a URL into an Airtable base and change a status field from "Empty" to "Process." Make.com watches that base and triggers the moment the status changes.

**Step 2: Research.**  
Make.com sends the URL to Perplexity API with a prompt asking for the product’s core features, price point, and target audience. Perplexity returns a short brief with source links.

**Step 3: Draft.**  
The brief goes to OpenAI API with three separate prompts in parallel:
1. Write a 200-word review in a skeptical but fair tone.
2. Write a 90-word email announcement.
3. Write three social media captions, each under 280 characters.

**Step 4: Review.**  
All three outputs land in a Google Doc. I also get an email notification with the drafts. I do not publish automatically. I read each piece, change about 15 percent of the wording, and either schedule it or delete it.

**Step 5: Archive.**  
Once I mark the Airtable record as "Done," Make.com moves the row to an archive tab and logs the date it was completed.

I run roughly 40 pieces through this system per month. It saves me about ten to twelve hours of research and drafting. My direct cost is approximately $60 per month across all subscriptions and API usage.

## One Honest Limitation

The workflow is only as good as the source material. If the product page is thin or the URL returns a 404 error, Perplexity returns garbage and OpenAI writes confident nonsense. I still have to fact-check every name, price, and claim before anything goes live. The automation handles the first draft; it does not handle accuracy.

## What I Would Do Differently If I Started Today

I would not try to build the whole chain at once. I would start with one trigger and one AI action—say, a new
