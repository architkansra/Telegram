# AI tools for passive income

# Building a Hands-Off Content Pipeline with AI Tools

I run a small digital products business that earns between $400 and $900 a month with less than five hours of active work per week. The system is not fully autonomous, but it is close enough that I can step away for a week and still see sales come in. Here is the stack I use, the exact steps I follow, and the one trade-off I accept.

## The Stack

I use six tools, none of which require me to train a model or manage infrastructure.

- **Claude** for long-form writing and product documentation
- **Copy.ai** for short-form sales copy and email subject lines
- **Midjourney** for product cover images and social thumbnails
- **ElevenLabs** for voiceovers when I turn written guides into audio products
- **Gumroad** for payment processing and automatic file delivery
- **Make.com** for connecting the content pipeline to email and distribution

Monthly subscription cost runs about $110 across these services. Gumroad takes a percentage of each sale, but I do not pay for hosting or customer support infrastructure.

## The Product

I sell Notion templates and short PDF guides targeted at freelance developers. The niche is small, which means lower competition and higher intent from buyers.

My process for a new product looks like this:

1. **Research:** I search developer forums and GitHub issues for a recurring pain point. Example: "tracking client payments across multiple freelance platforms."
2. **Drafting:** I prompt Claude to write a 12-page guide covering setup, templates, and common edge cases. I give it the exact structure I want, not a vague topic.
3. **Visuals:** I generate three Midjourney variations for the cover image and select the cleanest one.
4. **Audio version:** I feed the PDF text into ElevenLabs to produce a 25-minute audiobook. This becomes a second product tier at a higher price point.
5. **Listing:** I upload the PDF, the Notion template duplicate link, and the MP3 to Gumroad. I write the sales page using Copy.ai for the headline and bullet points, then rewrite the first paragraph myself.

## Distribution Automation

I do not manually post to social media. Instead, I built a Make.com scenario that triggers when I publish a new article on my personal blog.

- The scenario reads the blog RSS feed.
- It summarizes the article using Claude.
- It posts the summary with a link to my Gumroad product on X and LinkedIn.
- It adds new Gumroad customers to a ConvertKit sequence.

The email sequence is four messages over seven days. The first delivers the receipt and download link. The second asks a single question about how they are using the template. The third offers a 20% discount on the audio version. The fourth is a plain-text check-in. I wrote all four messages once; they run automatically.

## Honest Limitation

The biggest trade-off is quality control. AI-generated drafts convert poorly if I publish them without editing. I spend roughly 30 minutes polishing every article and sales page the AI produces. If I skip that step, my landing page bounce rate climbs and refund requests increase. Passive income from AI tools still requires a human editing pass before anything goes live.

## What I Would Do Again

If I were starting from zero today, I would pick one narrow developer problem, build one AI-assisted product around it, and automate only the delivery and email follow-up. I would not try to automate content creation, design, and customer support all at once. The income is real, but it scales only after the first product is solid enough to sell without daily intervention.
