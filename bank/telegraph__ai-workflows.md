# AI workflows

# How I Built an AI Workflow That Runs My Online Earning System

I used to write every email, landing page, and social post by hand. It took me twenty hours a week and left no time for the actual product. Now I run a repeatable AI workflow that handles the first draft of everything I publish, and I spend my time editing, strategy, and client calls instead of staring at a blank page.

Here is the exact setup I use.

## The workflow in five steps

**Step 1: Intake.** I collect every project in a single Airtable base. Each record has a topic, target audience, word count, tone, and call-to-action. When I add a new record, it triggers the automation.

**Step 2: Trigger and routing.** Make.com watches that Airtable base. When a new row appears, it sends the data to an LLM through an API call. I route creative work to one model and factual or technical work to another, depending on which handles the subject better.

**Step 3: Prompt chain.** I do not ask for a finished article in one prompt. I use a chain:
1. Outline generator (temperature 0.5)
2. Section-by-section draft writer (temperature 0.7)
3. Headline and meta-description spinner (temperature 0.9)

Each step feeds into the next. The outline becomes the context for the draft. The draft becomes the context for the headlines. This keeps the output tighter than a single long prompt.

**Step 4: Human review.** The finished draft lands in a Notion database with a status of "Needs Review." I spend about fifteen minutes on each piece: cutting fluff, inserting one specific client example, and checking any numbers or names the model invented. I never publish raw AI output.

**Step 5: Distribution.** Zapier moves approved drafts to WordPress, my email scheduler, and a social-media queue. The whole path from idea to scheduled post takes under an hour.

## Concrete numbers from my system

- **Time spent writing before:** 20 hours per week  
- **Time spent writing now:** 2 hours per week  
- **Pieces produced per week:** 12, up from 3  
- **Average draft time:** 90 seconds per 800-word article  
- **Monthly API cost:** roughly $40  
- **Human editing time per piece:** 15 minutes

## One honest limitation

The trade-off is voice drift. If I do not manually add personal stories, specific client names, and strong opinions, everything starts to sound the same—polished but generic. The workflow saves time, but it does not replace judgment. I still have to decide what is worth publishing and what is filler.

If you are building an automated online-earning system, treat AI as the draftsman, not the architect. The system runs faster, but you still have to sign off on the blueprint.
