# Content automation

# I Automated 80% of My Content Pipeline. Here's the Exact Stack.

I used to spend about six hours on every long-form post. Roughly ninety minutes went to research, two hours to drafting, forty-five minutes to formatting and uploading, and the rest to scheduling and promotion. Now I spend about ninety minutes total, and almost all of that is editing and judgment. The change wasn't a single tool. It was deciding which parts of "writing" were actually writing and which were just logistics wearing a costume.

Here's the pipeline I run now, with the specific tools and where I still refuse to let machines touch the work.

## The parts that are logistics

Research, outlining, first-draft scaffolding, formatting, tagging, scheduling, and repurposing are logistics. They follow rules. Rules can be automated. What cannot be automated is taste, positioning, and the one paragraph in every post where the reader finally trusts you. I'll come back to that.

## The stack

1. **Idea capture.** A simple RSS-to-spreadsheet flow. I subscribe to about thirty feeds in Feedly, export unread items weekly via an RSS-to-Google-Sheets connector, and a small script filters out anything below a minimum word count or without a specific keyword set I've defined. What survives lands in a "candidate" sheet. Cost: about $9/month for the connector.

2. **Outline generation.** For each candidate, I pass the title and a two-sentence summary into a prompt template that returns a structured outline: hook, three to five subheads, a "common mistake" section, and a closing. I review and edit every outline by hand. This takes about eight minutes. The machine writes the skeleton; I decide what the piece is actually about.

3. **First draft.** I feed the approved outline into a drafting prompt that asks for concrete steps, one honest limitation, and a specific number or tool name in every section. I set temperature low. The output is never publishable. It reads like a competent intern who has never met my audience. But it kills the blank page, and it usually gets me 60% of the way to a usable draft.

4. **Human edit.** This is where the ninety minutes live. I rewrite the hook, cut generic sentences, add real numbers from my own experience, and insert the one paragraph that makes the post mine. I also delete anything that sounds like it was assembled from a template.

5. **Publishing.** A webhook sends the final markdown to WordPress via the REST API, fills in categories and tags based on a mapping I maintain, and saves as a draft. I do a final read in the WordPress preview, hit publish. About four minutes.

6. **Repurposing.** The same draft gets chopped into a thread, a short email, and two quote images. This is a separate scenario that runs on a schedule. It takes me zero minutes; I just review the outputs.

Total tooling cost runs about $40/month. Time per post dropped from roughly six hours to ninety minutes. Across twelve posts a month, that's about fifty hours returned.

## The honest limitation

Automation flattens voice. Every automated first draft I receive sounds like every other automated first draft on the internet. The more I lean on the machine for actual sentences, the more my posts start to feel interchangeable. The fix is discipline: I never publish a sentence I didn't personally choose or rewrite. The machine is a research assistant that types fast, not a writer. When I forget that distinction, the posts get worse and the analytics quietly confirm it.

## When not to automate

I don't automate anything where a wrong fact costs trust. Statistics, legal claims, medical-adjacent advice, and anything quoting another person. I also don't automate the hook. The hook is the post. Everything else is negotiable.

## What I'd do differently starting now

I'd automate less at the beginning. Early on I tried to push the whole pipeline through in one flow, and I spent more time fixing bad drafts than writing fresh ones. The right order is: automate the boring parts first, prove they work, then touch drafting. And I'd keep a "do not automate" list pinned above my desk. Mine has four items on it. It's the most useful document in my whole setup.

Automation didn't make me a better writer. It gave me back the hours I needed to actually become one.
