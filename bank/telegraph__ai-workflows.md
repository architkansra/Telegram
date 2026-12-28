# AI workflows

# How I Built AI Workflows That Earn While I Sleep

I used to spend four hours every morning writing product descriptions, scheduling social posts, and answering the same customer questions. My online store was profitable, but I was the bottleneck. Now I run the same operation with AI workflows that handle the repetitive work while I focus on strategy.

Here is the system I built, the tools I use, and the one thing it still cannot do.

## The workflow that replaced my mornings

I connect five tools in a sequence that runs without me:

1. **Airtable** holds my product inventory. When I add a new item, it triggers the workflow.
2. **Make.com** watches that Airtable base. When a new row appears, it sends the product name and raw specs to an AI model.
3. **OpenAI API** writes the product description, SEO title, and three ad variations. I give it strict constraints: under 150 words, no hype words, include two customer benefits.
4. **Make.com** pushes the finished copy back to Airtable and then to my Shopify store as a draft product.
5. **Zapier** posts the ad variations to my social media scheduler at set intervals.

The entire chain takes about ninety seconds. I used to do that same work manually in roughly three hours.

## How I price the output

I sell digital templates through a Shopify store and a Gumroad shop. One workflow generates the sales page copy, the email sequence, and the delivery link automatically. When a customer buys, Stripe triggers Zapier, which sends the template file and adds the buyer to a ConvertKit sequence. That single workflow brought in roughly $2,200 last month with less than twenty minutes of maintenance per week.

I track the numbers in a Google Sheet that pulls data from Stripe and Shopify via Make.com. I know exactly which workflow is responsible for which revenue stream, so I can double down on the ones that perform and kill the ones that do not.

## The prompts I actually use

For product descriptions, I use a system prompt that looks like this:

> Write a product description for {{Product Name}}. Raw specs: {{Specs}}. Constraints: maximum 150 words, no superlatives (best, amazing, revolutionary), include two concrete customer benefits, end with a one-sentence call to action. Tone: helpful specialist, not hype.

For email sequences, I feed the AI the customer’s purchase history and ask for a three-email nurture flow: delivery confirmation, usage tip, and related product suggestion. I review each email before it goes live, but the drafting time dropped from forty minutes to about four minutes per sequence.

## One honest limitation

The trade-off is quality control. The AI occasionally invents product features or misstates a specification, so I still spend one afternoon each month auditing the outputs before they publish. I do not fully trust unattended AI to write customer-facing copy without a human review step, especially for technical products where accuracy matters.

## How to start without breaking anything

Pick one repetitive task that costs you at least two hours a week. Map every step from trigger to delivery. Choose two tools you already use and connect them with Make.com or Zapier. Add one AI step with a tightly constrained prompt. Test it on ten items before you scale to one hundred.

If you try to automate your entire business at once, you will break something. Start with a single workflow, measure the time saved, and expand from there.
