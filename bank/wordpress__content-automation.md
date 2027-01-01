# Content automation

# How I Automate Content for My WordPress Sites

I run several niche WordPress sites that earn through affiliate links and display ads. Writing every post by hand used to cap my output at one article per week. I built a content automation system that handles research, drafting, and publishing while I focus on editing and promotion.

Here is the exact workflow I use.

## 1. Topic sourcing
I maintain a Google Sheet with columns for keyword, search volume, competition score, target URL, and publication status. Once a month, I pull a batch of keywords from Ahrefs and Ubersuggest and paste them into the sheet. I only select keywords where I can realistically rank on page one within six months.

## 2. Brief generation
I use Make (formerly Integromat) to watch for new rows marked "Ready." When a row is added, the scenario sends the keyword to an AI writing tool through an API connection and requests an outline with H2 and H3 headings. The output lands back in the sheet under a "Brief" column.

## 3. Drafting
A second Make scenario pulls the approved brief and sends it to OpenAI's API with a custom prompt I store in a Notion document. The prompt instructs the model to write 800 to 1,200 words, include a short introduction and conclusion, and avoid fluff phrases. I set the temperature to 0.7 and max tokens to 3,000. The draft returns to the sheet within two minutes.

## 4. Human editing
I copy the draft into the WordPress editor. I rewrite the first paragraph to sound like my own voice, add specific examples from my experience, insert affiliate links, and upload two compressed images. This editing step takes me about 20 minutes per article. I never publish raw AI output.

## 5. Scheduling
I set the WordPress post status to "Scheduled" for Tuesday and Thursday mornings. The site publishes automatically while I work on other tasks.

## Tools and monthly costs
- Google Sheets: free
- Make: $9 per month for the core plan
- OpenAI API: roughly $15 to $30 per month depending on volume
- WordPress: included in my existing hosting
- Grammarly: free tier for final proofreading

## One honest limitation
Automation increases volume, but it does not replace judgment. If I skip the editing pass, the content reads generically and affiliate clicks drop. The system works because I treat the AI as a first-draft writer, not a replacement for my editorial voice.

If you want to start, pick one category on one site and automate only the outline and draft stages. Add your own editing before you hit publish.
