# AI workflows

# How I Automate Client Research With an AI Workflow

I used to spend four hours every Monday manually gathering background information before discovery calls. I would open a client’s website, scroll through their About page, search for recent press coverage, copy notes into a Google Doc, and then try to synthesize talking points before the call started. It was repetitive, and I often missed small but important details.

I built an AI workflow to replace that manual process. Here is the exact setup I use, the tools involved, and the one trade-off I accept.

## The workflow in five steps

**Step 1: Intake form**
The client fills out a Typeform with their company name, website, industry, and main goals for our call. Typeform costs $25 per month on the plan I use.

**Step 2: Trigger the automation**
I use Make (formerly Integromat) to watch for new Typeform submissions. When a submission arrives, Make starts a scenario that costs roughly $9 per month at my volume.

**Step 3: Research the company**
Make sends the company name and website to Perplexity AI through its API. I ask it to return a 150-word summary covering what the company does, who their competitors are, and any notable funding or leadership changes. Perplexity costs $20 per month.

**Step 4: Draft the briefing memo**
Make passes the Perplexity summary and the Typeform answers to OpenAI’s GPT-4o via API. My prompt instructs it to produce a one-page briefing memo with three sections: client context, suggested questions, and risks to watch for. This step costs about $0.04 per run.

**Step 5: Save and notify**
Make creates a new page in a Notion database called “Client Briefs,” pastes the memo, and sends me a Slack notification with a link. Notion is free for my usage; Slack is free on the basic plan.

## The numbers

Before the workflow, I spent roughly four hours per client on research and memo writing. Now, the entire process runs in about twelve minutes, and I spend five minutes reviewing the memo before the call. That is an 80 percent reduction in prep time.

My monthly tool stack costs approximately $54. If I run five client intakes in a month, the cost per intake is about $10.80 plus a few minutes of review time.

## The honest limitation

The workflow is only as good as the data the client provides. If someone enters an outdated website or a generic landing page, Perplexity returns shallow or incorrect information. I still have to verify the company’s core offering and recent news before the call; the AI drafts the memo, but I am responsible for its accuracy.

## What I would do next

If you want to replicate this, start with one client type and one repetition. Build the Make scenario, test it with three dummy submissions, and measure how much time you save before adding more steps or tools. Do not try to automate your entire business at once. Pick the most boring, repeatable task you do weekly and let the workflow handle it while you keep the final review.
