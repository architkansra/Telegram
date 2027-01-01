# Content automation

# How I Automate Content Publishing Without Losing Quality

I run three niche sites and used to publish everything by hand. That stopped working when I hit twenty articles per week across the network. I built a content automation system that handles drafting, formatting, and distribution, but I still edit every piece before it goes live.

Here is the exact setup I use.

## The workflow

**1. Idea capture in Airtable**
I keep one base per site. Each record has these fields: topic, primary keyword, target word count, status, draft, final, and publish date. When I add a new idea, I set the status to "queued." I aim for six hundred to eight hundred words per article.

**2. Automated drafting**
A Make scenario watches the Airtable base. When a record moves to "queued," the scenario sends the topic and keyword to an LLM API with a strict prompt: write an outline, then expand each section into markdown, include H2 and H3 headers, and end with a summary. The API returns the draft, which the scenario writes back into the Airtable "draft" field. API cost runs about two cents per article at current token rates.

**3. Manual review**
I never auto-publish. I open the draft, read it aloud, fix awkward transitions, replace generic examples with specific ones, and verify any factual claims. This takes fifteen to twenty minutes per piece. If the draft is unusable, I reject it and write from scratch, which happens about one time in ten.

**4. WordPress deployment**
Once I change the status to "ready," a second Make scenario pushes the content to WordPress via the REST API. It creates the post, assigns the category, sets the featured image from a predefined Unsplash source URL, and applies the publish date stored in Airtable. The scenario also adds the primary keyword to the Yoast SEO focus keyphrase field through a custom meta update.

**5. Repurposing**
The same record triggers a Zapier workflow that sends the headline and excerpt to my newsletter platform, and a separate Make scenario pulls the first three hundred characters plus a link for social posting. I write unique social captions manually; I do not automate those.

## Tools and stack

- Airtable: content database and editorial calendar
- Make: automation glue between apps
- WordPress REST API: publishing endpoint
- OpenAI API or Anthropic API: text generation, depending on which model performs better for the niche
- Unsplash: featured image source
- Zapier: newsletter integration

Total monthly spend for the automation layer sits between forty and seventy dollars, mostly API usage and Make operations.

## The honest limitation

Automation speeds up production, but it does not remove the need for editorial judgment. The biggest trade-off is time: I save roughly ninety percent of the copy-paste and formatting work, yet I still spend about half my total production hours on editing and fact-checking. If I skip that step to publish faster, the content reads like generic filler, and search traffic drops within weeks. The system works because it handles the mechanical parts while I keep the voice and accuracy under my control.

If you are publishing more than ten pieces a week and find yourself spending more time formatting than writing, this stack is worth replicating. Start with one site, one Airtable base, and one Make scenario. Add complexity only after the first ten posts publish cleanly.
