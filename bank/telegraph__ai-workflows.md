# AI workflows

# How I Built a Hands-Off AI Workkit That Runs While I Sleep

I used to spend my mornings moving text from emails into a spreadsheet, then rewriting each row into a draft post. It was repetitive, and I kept missing messages because my inbox was too noisy. I decided to build a pipeline that handles the intake and first draft automatically, leaving me only the editing and publishing steps.

Here is the exact setup I run, with the tools and numbers I use.

## The workflow in seven steps

**Step 1: Capture the source.**  
I use a dedicated Gmail label called `AI-Draft`. When a useful email arrives, I apply that label manually or with a Gmail filter. The label is the trigger for everything downstream.

**Step 2: Watch for new labels.**  
I run a scenario in Make that monitors that Gmail label. The scenario checks for new matches every 15 minutes. When it finds one, it pulls the sender, subject line, and body text into variables.

**Step 3: Clean the input.**  
Before sending anything to an AI model, I run the body text through a simple text formatter in Make that strips email signatures, quoted reply chains, and HTML tags. I only want the core message.

**Step 4: Generate the first draft.**  
The cleaned text goes to the OpenAI API with this system prompt:

> You are an assistant that turns raw notes into newsletter drafts.  
> Write a 150-word draft in a conversational tone.  
> Do not include greetings or sign-offs.  
> Output only the draft text.

The model returns a draft that usually needs only light editing.

**Step 5: Store it for review.**  
I push the draft, the original sender, and the source subject into an Airtable base called `Drafts`. Each record gets a status field set to `Pending Review`. Airtable gives me a single queue to scan instead of hunting through emails.

**Step 6: Alert me.**  
Make sends a Slack message to my workspace with a link to the new Airtable record. The message says: `New draft ready: [subject]`. I click the link, open Airtable, and read the draft.

**Step 7: Edit and publish.**  
I spend about five minutes per draft adjusting tone, adding a headline, and moving it to my publishing calendar. Then I copy it into my CMS and hit schedule.

## The numbers behind it

- **Make scenario runs:** roughly 60 times per week, depending on volume.
- **OpenAI cost:** about $0.004 per email processed, mostly from input and output tokens.
- **Time saved:** approximately five hours per week that I used to spend on manual transcription and first-draft writing.
- **Setup time:** I built the first version in one afternoon and fixed the edge cases over the following weekend.

## The honest limitation

The biggest trade-off is quality control at scale. If I let the pipeline run without reviewing the Airtable queue, the drafts start to sound generic and occasionally misrepresent the original sender’s intent. The automation handles the mechanical work, but it does not replace editorial judgment. I still have to read every record before it goes live, which means the system saves time on production but not on oversight.

If you want to replicate this, start with one trigger and one destination. Add the AI step only after you confirm the data is moving correctly. A broken automation that sends bad drafts to your publishing queue creates more work than it saves.
