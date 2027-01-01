# AI workflows

# Building a Repeatable AI Workflow for Online Income

I remember the first time I tried to let an AI write my entire freelance proposal stack. I fed it a client brief, hit generate, and sent the output without reading it. The client replied with a single question: "Did you actually read my project description?" I lost the gig. That failure taught me that AI works best inside a workflow, not as a replacement for one.

Here is the system I use, broken into steps with the tools and numbers I actually track.

## Step 1: Capture the brief in a structured form

I use a simple intake form connected to a database. The form asks for five fields only: project budget, deadline, scope in bullet points, preferred tone, and final deliverables. When a submission arrives, it lands in a Notion database where I can see the raw text next to my status column: New, Drafting, Review, Delivered, Paid.

This step takes me about two minutes per client. The structure matters because vague input produces vague AI output. I do not paste a freeform email into the AI; I paste the filled form fields.

## Step 2: Run a prompt chain, not a single prompt

I never ask the AI to "write a proposal" in one shot. I use a three-prompt chain saved in a text expander:

- Prompt one extracts the client's requirements into a checklist format.
- Prompt two turns that checklist into a section-by-section outline.
- Prompt three writes each section individually, one at a time.

I run this through Make (formerly Integromat), which watches my Notion database and sends the brief to the OpenAI API. Settings I use: temperature 0.2 for the extraction prompt, 0.7 for the writing prompts, and a max token limit of 1,500 per call to keep the output tight.

This chain produces roughly 800 to 1,200 words per project. From blank page to first draft, it takes about eight minutes. Without the chain, I used to spend 45 minutes staring at a blinking cursor.

## Step 3: Review with a hard rule

I never deliver AI-generated text without reading it aloud. I paste the draft into a Google Doc, turn on screen reading, and mark up anything that sounds generic or repeats the client's name too often. I budget 15 minutes per 1,000 words for this review.

The rule is simple: if I cannot explain a sentence to the client in a phone call, I delete it or rewrite it. This catches the hallucinated statistics and awkward phrasing that make AI writing obvious.

## Step 4: Deliver with a human layer

I export the final document as a PDF and attach a two-minute Loom video where I walk through the proposal section by section. The video is not scripted by AI; I record it myself so the client hears a real voice and sees a real face. I send the package via Gmail with a subject line that references the client's project name, not a generic template.

## Step 5: Track income and time

I log every project in Airtable with columns for hours spent, AI minutes used, client payment, and net hourly rate. Across roughly 12 AI-assisted projects per month, I average about 40 minutes of saved drafting time per project. My effective rate has moved from around $35 per hour to roughly $60 per hour because the administrative drag dropped, not because I raised prices.

## The honest limitation

The trade-off is discipline. The prompt chain breaks if I skip the review step. In my experience, unedited AI output contains roughly one factual error or awkward phrase per 800 words. Finding and fixing those mistakes after a client has already seen the draft costs more time than the AI saved
