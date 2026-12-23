# AI workflows

# My AI Workflow for Automated Online Earnings

I run a small portfolio of niche websites. For years, I wrote every article by hand, then spent afternoons formatting, scheduling, and promoting them. My income capped at whatever I could personally type. That changed when I stopped treating AI as a chatbot and started treating it as an assembly line.

Here is the exact workflow I use, with the tools and numbers I actually track.

## Step 1: Topic sourcing

I maintain a spreadsheet with 200 keyword ideas. I pull search volume and competition data using Ahrefs, then sort by a simple score: volume divided by difficulty. I pick the top ten and move them into a Google Sheet tab called "Queue."

## Step 2: Brief generation

I use a Make.com scenario that watches that Queue tab. When a row gets marked "Ready," the scenario sends the keyword to Perplexity with a prompt that asks for: the top three competing articles, their word counts, their headings, and the most common reader questions in the comments. Perplexity returns a structured brief. I paste that into Notion.

## Step 3: Drafting

I feed the brief into a custom GPT I built through the OpenAI API. The prompt enforces my house style: short sentences, one idea per paragraph, no passive voice, and a 1,200-word target. The model outputs a first draft in about 90 seconds. I copy it into a Google Doc.

## Step 4: Human edit

I read the draft aloud and cut anything that sounds generic. I add one personal example from my own site management—usually a specific mistake I made and what I learned. This edit takes me 20 minutes per article. Without it, the draft reads like every other
