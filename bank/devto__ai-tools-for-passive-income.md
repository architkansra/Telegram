# AI tools for passive income

# Building a Semi-Automated Content Pipeline for Passive Income

I run a small network of niche websites that earn money through affiliate links and a single digital product. The writing and distribution are handled by an AI pipeline I built myself. I still review every piece before it goes live, but the mechanical work—research outlines, first drafts, formatting, and scheduling—happens without me touching it daily.

Here is the exact stack and process I use.

## The stack

- **Make.com** for workflow automation
- **OpenAI API** for drafting and summarizing
- **Notion** as a content database and approval queue
- **WordPress** as the publishing endpoint
- **Gumroad** for the digital product
- **ConvertKit** for email capture and follow-up sequences
- **Text Blaze** for inserting affiliate links and disclosures

Monthly tool costs stay under $60.

## The pipeline

**Step 1: Topic intake**  
I keep a Google Sheet with three columns: keyword, target audience, and affiliate product. When I add a row, a Make scenario triggers.

**Step 2: AI brief generation**  
The scenario sends the keyword to the OpenAI API with a prompt that asks for an H1, five H2s, a 150-word introduction, and a list of search-intent questions to answer. The output lands in a Notion database as a draft page with a status of "Needs Review."

**Step 3: Draft expansion**  
Once a day, I open Notion and select drafts marked "Needs Review." I send each outline back to the API with a second prompt that expands each H2 into 300 to 400 words, including one concrete example and one shortcoming of the approach. I paste the result back into Notion.

**Step 4: Human edit**  
I read the draft aloud. I cut generic transitions, replace vague claims with specific numbers, and insert my affiliate links using a Text Blaze snippet that also adds the required disclosure. This takes 12 to 18 minutes per article.

**Step 5: Publish and distribute**  
I change the Notion status to "Ready." Make watches for that status, pushes the content to WordPress via the REST API, schedules it for the next morning at 8:00, and adds the subscriber to a ConvertKit sequence.

**Step 6: Monetization**  
Each article ends with a call to action for a $19 PDF guide sold on Gumroad. The guide is a compiled checklist of the tools and steps I write about. ConvertKit sends a three-email welcome sequence to anyone who downloads a lead magnet, with the product link in the second email.

## Numbers

I publish four articles per week. My active involvement is about two hours per week total, mostly editing. The sites currently earn between $120 and $400 per month, split roughly 60 percent affiliate commissions and 40 percent digital product sales. The income is passive in the sense that a published article keeps earning while I sleep, but it is not passive in the setup sense.

## The honest trade-off

Fully unedited AI drafts publish faster, but they convert worse. Readers bounce when the tone sounds generic, and affiliate clicks drop. I learned that the human edit is not optional; it is the difference between a page that earns cents and one that earns dollars. If you remove the review step, you save time but lose revenue.

If you want to replicate this, start with one site, one keyword category, and one product. Automate the boring parts, keep the judgment parts for yourself, and let the pipeline run in the background.
