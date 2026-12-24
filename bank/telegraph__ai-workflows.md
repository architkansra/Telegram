# AI workflows

# My AI Workflow for Client Content: A Step-by-Step Breakdown

I run a freelance writing operation that delivers about sixteen articles per month across four retainer clients. The work used to eat twenty-five hours of my week. Now it takes roughly six, and the difference is a repeatable AI workflow I built piece by piece.

Here is how it works, tool by tool.

## The intake

Every project starts with a short Typeform. The client drops in a topic, target word count, tone notes, and any source URLs they want me to reference. When the form is submitted, Zapier grabs the data and creates a new row in a Notion database I use as a production tracker. That row contains the client name, due date, brief, and a status dropdown that moves from "Research" to "Drafting" to "Review" to "Published."

This step takes zero manual effort once the form is live. It also means I never lose a brief in an email thread.

## Research

I open the Notion row and paste the topic into Perplexity. I ask it to surface five recent, credible sources and summarize the main arguments in each. I copy those summaries into a dedicated research page inside the same Notion entry, along with the original links.

I do not let the AI write the article yet. At this stage I am only collecting material. I usually spend fifteen minutes skimming the sources and adding my own notes about which angles feel fresh and which are overdone.

## Drafting

Once the research page is filled, I open Claude and paste a prompt that looks like this:

> Write a 1,200-word article for [client name] about [topic]. Audience: [audience description]. Tone: [tone notes]. Use the attached research. Include an introduction, four body sections with H2 headings, and a conclusion. Do not use bullet points in the introduction. Cite sources inline where appropriate.

I attach the Notion research page as context. Claude returns a first draft in under a minute. I paste that draft into a Google Doc linked from the Notion row.

## Human editing

This is where the workflow stops being automatic. I read the draft aloud and rewrite anything that sounds generic. I typically cut 15 to 20 percent of the AI-generated text and add two or three original examples from my own experience or from client case studies. I also check the inline citations against the live links to make sure they actually support the claims.

I run the edited draft through Hemingway App to catch long, passive sentences, then through Grammarly for a final spelling pass. Total editing time: about thirty minutes per article.

## Publishing and invoicing

When the draft is approved, I change the Notion status to "Published." That triggers a second Zapier zap that creates a draft post in WordPress, copies the headline and body text into the editor, and assigns the correct category. I log in, add the featured image, schedule the post, and hit publish.

At the end of the month, I count the published rows in Notion, multiply by my per-article rate, and generate the invoice in Stripe. The whole billing step takes five minutes.

## The numbers

Before this workflow, I spent roughly ninety minutes researching and ninety minutes drafting each article by hand. Now the AI-assisted portion—research plus first draft—takes about twenty minutes, and my total hands-on time per piece is down to forty-five minutes. At sixteen articles per month, that frees up roughly twelve hours I use for client calls, business development, or simply not working.

## One honest limitation

The biggest trade-off is voice. AI drafts are grammatically clean but often sound like every other article on the internet. I spend a large part of my editing time stripping out phrases like "in today's digital landscape" and replacing them with specifics
