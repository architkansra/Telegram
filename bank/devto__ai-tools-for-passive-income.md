# AI tools for passive income

# Building a Semi-Passive Income Stream with AI Tools

I run a small developer-focused content site that earns money through affiliate links and a paid Notion template. I did not build it by writing every word myself. I built it by treating AI as a production line: one tool drafts, another designs, another handles delivery, and I only step in for quality control.

Here is the exact stack I use and how the pieces fit together.

## The Stack

- **Writing:** OpenAI API (GPT-4) via a custom Python script
- **Images:** Midjourney for header and social images
- **Publishing:** Hugo static site hosted on Netlify
- **Payments:** Gumroad for the digital product
- **Automation:** Make (formerly Integromat) to move drafts from Notion to Hugo
- **Analytics:** Plausible (lightweight, no cookies)

Total monthly tool cost: about $47.

## The Workflow

I pick one narrow topic per week—something like "self-hosted monitoring for small teams" or "API rate-limit strategies." The topic comes from actual questions I see in developer forums, not from keyword tools.

1. **Drafting:** I feed a structured prompt into my Python script. It asks for an outline, then section-by-section drafts with code examples. The output lands in a Notion database.
2. **Editing:** I rewrite the introduction, verify every code block, and cut fluff. I never publish raw AI output.
3. **Visuals:** I generate one header image in Midjourney and one Open Graph image in Canva.
4. **Publishing:** Make watches the Notion database. When I change a status to "Ready," it pulls the Markdown, commits it to the Hugo repo, and Netlify rebuilds the site.
5. **Monetization:** Each article includes one or two affiliate links to developer tools I actually use. At the end of high-traffic articles, I link to a $29 Notion template I sell on Gumroad.

## Numbers

After the system was running, the site settled into roughly 12,000 monthly page views. It earns between $600 and $1,200 per month, split roughly 60/40 between affiliate commissions and template sales. I spend about five hours a week on maintenance—mostly editing and answering support emails for the template.

## The Honest Limitation

The biggest trade-off is voice. AI drafts are grammatically correct but often sound like every other tech blog. If I do not spend significant time editing, the content blends in and stops converting. Passive income from this setup is only passive after the editorial work is done; the automation handles publishing, not trust.
