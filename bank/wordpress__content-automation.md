# Content automation

# My Content Automation System: From Idea to Publish in Under an Hour

I used to spend six hours writing a single blog post. Now I publish three pieces a week and still write the final drafts myself. The difference is not a magic tool; it is a repeatable pipeline that handles the mechanical work so I can focus on editing and voice.

Here is the exact stack and workflow I run.

## The tools I use

- **Airtable** for the content calendar. Each record tracks the primary keyword, target word count, audience, tone, and status (Idea, Draft, Ready, Published).
- **Make** to move data between apps without writing custom code.
- **OpenAI API** for first drafts. I use the API rather than the chat interface because I can set temperature, max tokens, and system instructions consistently.
- **Unsplash** for feature images, matched by keyword.
- **WordPress REST API** to push finished drafts directly into my site as draft posts.
- **Grammarly** for the final readability and grammar pass.

The monthly cost for this stack sits around fifty dollars, not counting the WordPress hosting I already pay for.

## The workflow, step by step

First, I fill out an Airtable row with a keyword and a target word count, usually between eight hundred and twelve hundred words. I leave the status as "Idea."

When I am ready to produce, I change the status to "Draft." Make watches for that change and triggers an OpenAI completion. My system prompt tells the model to act as a subject-matter expert, write in active voice, avoid generic introductions, and structure the piece with H2 headings. I pass in the keyword, the target audience, and the desired word count. Temperature is set to 0.7 so the output is focused but not robotic.

The draft returns to Airtable as a long-text field. I never publish raw output. I open the record, rewrite the first and last paragraphs, insert one specific example from my own experience, and add internal links to two or three older posts on the same topic. This is where the piece stops sounding like a machine and starts sounding like my site.

Next, I pull a feature image from Unsplash using the primary keyword as the search term. I resize it to twelve hundred by six hundred thirty pixels, which fits my theme’s featured image area without slowing down page load.

Finally, Make sends the cleaned HTML, title, meta description, and image URL to the WordPress REST API. The post arrives in my WordPress dashboard as a draft. I log in, assign categories and tags, set the featured image, and click publish.

On a production Sunday, I batch eight to ten articles. The automation handles research summaries and first drafts in about twenty minutes total. My editing time averages twenty-five minutes per article. That puts the full cycle from idea to published post under an hour per piece.

## Quality control rules I follow

I have three hard rules that keep the automation from degrading the site:

1. **No unsourced claims.** If the draft includes a statistic, I either verify it or delete it.
2. **No generic conclusions.** I always write the final section myself, usually tying the topic back to a specific problem my readers email me about.
3. **One personal example per post.** A case study, a mistake I made, or a screenshot from my own dashboard. This is the part readers remember, and it is the part automation cannot invent.

## The honest trade-off

The biggest limitation is voice drift. Because the first drafts come from a language model, every piece starts with a similar rhythm and sentence structure. If I am not careful during editing, ten articles can start to feel like they were written by the same bland consultant. I have to spend extra time breaking up long paragraphs, varying sentence length, and inserting my own phras
