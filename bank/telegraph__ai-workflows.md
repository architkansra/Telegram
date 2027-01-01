# AI workflows

# How I Built an AI Workflow That Writes and Publishes While I Sleep

I used to spend Sunday nights rewriting product descriptions for three affiliate sites. It took four hours and left me too drained to write anything original. I stopped treating writing like a craft and started treating it like an assembly line.

Here is the exact workflow I run, the tools I use, and what it actually costs.

## The workflow in six steps

**Step 1: Capture the input**  
I drop a product URL into a Google Sheet. A Make scenario watches that sheet for new rows. When a URL appears, the scenario grabs the cell and passes it to the next module.

**Step 2: Pull the source data**  
I use a no-code web scraper to extract the product title, specifications, price, and feature list from the page. I feed that raw text into an OpenAI model with a strict system prompt: write an 800-word review, cover pros and cons, address the target buyer directly, and keep a skeptical but fair tone.

**Step 3: Generate the draft**  
The AI returns a draft. I save it to a Notion database with the status "Draft." This happens automatically. I do not touch it yet.

**Step 4: The human pass**  
I open the draft, read it aloud, and change two things: I replace one generic adjective with a specific detail, and I add one sentence about how I would actually use the product. This takes eight minutes. Without this step, the piece sounds like every other AI review on the internet.

**Step 5: Publish**  
Make pushes the final text to WordPress via the REST API and sets it to publish at 6:00 AM. I never log into the CMS for routine posts.

**Step 6: Distribute**  
The same scenario posts a 280-character summary and the link to X and LinkedIn. The whole chain runs without me touching it after the sheet entry.

## The numbers

- **Setup time:** One weekend  
- **Articles per week:** 12  
- **Cost per article:** About $0.14 in API tokens  
- **My active time per article:** Under 10 minutes  
- **Monthly output:** Roughly 48 published pieces

## The honest limitation

The scrapers break. If a merchant changes their page structure, the module pulls empty fields and the AI hallucinates specs. I have to open Make, fix the selector, and re-run the row. I also lose voice if I skip the human pass, so the workflow saves time but not judgment.

This is not a set-and-forget money machine. It is a repeatable system that moves the blank page from the front of my day to the back, so I spend my actual writing time on the pieces that deserve it.
