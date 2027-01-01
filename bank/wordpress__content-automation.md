# Content automation

# How I Automate Content Publishing Without Losing Quality

I run three niche sites and publish roughly twelve articles a month across them. For a long time, I wrote, formatted, and scheduled everything by hand. I burned out. Now I use a content automation pipeline that handles the mechanical work while I keep the editorial decisions.

Here is the exact setup I use, the tools involved, and where it still falls short.

## The stack

- **Airtable:** Content calendar and brief database
- **Make:** Workflow automation between apps
- **OpenAI API:** First-draft generation
- **WordPress:** CMS and publishing
- **Buffer:** Social media distribution
- **Unsplash:** Featured images

I pay for the middle-tier plans of each tool. The combined monthly cost is under $150.

## The workflow

**Step 1: Log the brief.**  
I create a record in Airtable with the target keyword, intended audience, word count (usually 900 to 1,200 words), and three subheadings I want covered. I set the status to "Ready."

**Step 2: Generate the draft.**  
Make watches the Airtable base. When a record flips to "Ready," it sends the brief to the OpenAI API using a prompt template I saved. The template instructs the model to write in a direct, first-person voice, include H2 tags, use bullet points for lists, and leave bracketed placeholders where I should insert internal links. The draft returns in under two minutes.

**Step 3: Push to WordPress.**  
Make creates a new WordPress post with the draft body, sets the post status to "Pending Review," and assigns the category based on a dropdown in Airtable.

**Step 4: Human edit.**  
I open WordPress, replace the generic introduction with something specific, add a featured image from Unsplash, insert two or three internal links to older articles, and rewrite the conclusion so it ends with a clear next step. This editing pass takes me about twenty minutes per article.

**Step 5: Schedule and distribute.**  
I set the publish date in WordPress. At the same time, Make pulls the headline and meta description and queues three social posts in Buffer—one for X, one for LinkedIn, and one for Facebook—spaced across the week after publication.

## The numbers

Before automation, producing one article took me about ninety minutes from idea to scheduled post. Now the mechanical portion—drafting, CMS entry, and social queuing—takes under five minutes. My hands-on time per article is roughly twenty-five minutes. Across twelve articles a month, that saves me about thirteen hours.

## The honest limitation

The first drafts are structurally clean but generic. They lack original data, personal anecdotes, and strong opinions. If I publish them untouched, regular readers can tell the difference. The trade-off is speed versus voice: I save time on production, but I must rewrite the opening and closing sections of every piece myself to keep the site sounding like me.

Automation handles repetition. I handle judgment.
