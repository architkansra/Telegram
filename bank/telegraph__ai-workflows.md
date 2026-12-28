# AI workflows

# How I Run AI Workflows to Earn Online Without Spending All Day at the Keyboard

I use AI to handle the repetitive parts of my online work, but I do not let it run unattended. My system earns money through affiliate content and niche site updates, and the workflow is built around four tools I pay for monthly: Google Sheets, Make, the OpenAI API, and WordPress. I keep a human in the loop at two specific points, and that is what keeps the income steady.

## The workflow I run every week

I start with a Google Sheet that contains three columns: product name, affiliate link, and target keyword. I add rows whenever I find a product worth writing about. There is no limit to how many rows I keep; the sheet currently holds a few hundred entries, but I only process a batch of ten at a time.

Make watches that sheet. When I mark a row as "ready," Make sends the product name and keyword to the OpenAI API with a prompt I wrote myself. The prompt asks for an 800-word product roundup with a short introduction, three use cases, a comparison table, and a buying recommendation. I specify a tone that sounds like a practical buyer, not a salesperson, and I include a rule to never invent prices or specifications.

The API returns the draft, and Make pushes it to WordPress as a pending post. I do not publish it immediately. I open the draft, read it once, fix any awkward phrasing, insert my affiliate links where the prompt left placeholders, and hit publish. From row to published article, the active work takes me about fifteen minutes per piece.

## The numbers behind it

- I produce ten articles per week using this method.
- Without AI, the same output would take me roughly four hours per article. With the workflow, my total weekly time is about two and a half hours, mostly spent reviewing and formatting.
- Each article costs me roughly thirty cents in API fees and automation operations.
- A single article that ranks and converts typically earns between $15 and $60 per month in affiliate commissions, depending on the niche and product price.

The math only works because I am not rewriting from scratch. I am editing a generated draft that is already 80 percent complete.

## The honest limitation

AI drafts occasionally hallucinate details or miss the specific angle I want. If I publish without reading, the tone drifts toward generic marketing language and readers notice. That trade-off means I cannot fully automate the publishing step. I have to review every article before it goes live, which caps how much volume I can handle alone.

## How to start without overcomplicating it

Pick one repeatable content type you already write, such as product comparisons or service roundups. Build a sheet with the inputs you need, connect it to Make or Zapier, and send one row to an AI model with a tight prompt. Publish the first five manually and measure how much editing each one requires. If the edits take longer than writing from scratch, adjust the prompt before scaling. Once the workflow is stable, add a second content type, but never remove the final human review.
