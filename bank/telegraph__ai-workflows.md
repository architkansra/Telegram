# AI workflows

# My AI Workflow for Automated Online Earning

The first workflow I built took three hours to set up and earned $14 in its first month. It was not perfect, but it proved the model: a repeatable sequence that turns raw input into published content with minimal manual effort.

Here is the exact stack I use and the steps I follow.

## The Tools

- **Google Forms** for intake
- **Make.com** (formerly Integromat) as the automation glue
- **OpenAI API** for text generation
- **Airtable** for queuing and review
- **WordPress** for publishing

Total monthly cost for this setup runs between $12 and $30 depending on volume.

## The Four-Step Workflow

**Step 1: Capture the input.**  
I use a Google Form with three fields: topic, target audience, and desired format (email, blog post, or social thread). Each submission creates a new row in a Google Sheet.

**Step 2: Send to the AI.**  
Make.com watches the sheet. When a new row appears, it sends a prompt to the OpenAI API. The prompt follows a fixed structure:

> Role: You are a direct-response copywriter.  
> Task: Write a 400-word [format] about [topic] for [audience].  
> Constraints: Use short paragraphs. No bullet lists. Include one specific example. End with a single call to action.

The API returns the draft in under ten seconds. Cost per generation is roughly $0.01 to $0.03.

**Step 3: Review in Airtable.**  
The draft lands in an Airtable base with a status field set to "Pending." I open the record, read the output, and either approve it, edit it, or reject it. About 75 percent of drafts need only light edits before approval.

**Step 4: Publish.**  
Once I flip the status to "Approved," Make.com pushes the text to WordPress as a draft post. I log in once per day, add an image, and hit publish.

## The Numbers That Matter

- Setup time: three to five hours for the first version
- Time per published piece after setup: eight to twelve minutes
- Average output length: 350 to 500 words
- Rejection rate: roughly one in four drafts
- Break-even point: reached after approximately 40 published pieces at my current service rates

## The Limitation

The honest trade-off is that the AI occasionally invents statistics or misstates product details. I cannot publish anything without fact-checking claims and verifying links. The workflow saves me drafting time, but it does not remove editorial responsibility. If you are not willing to review every output, the automation will eventually publish an error.

This system works because it treats AI as a draftsman, not a publisher. The machine handles the blank page; I handle the judgment.
