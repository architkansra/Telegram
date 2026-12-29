# AI tools for passive income

# Building a Hands-Off Income Stream with AI Tools

I run three small income streams that together bring in roughly $1,200 to $1,800 per month. I did not build them by trading hours for dollars. I built them by connecting AI tools to distribution channels and letting them run with minimal daily attention.

Here is the actual stack I use, the specific steps, and the numbers behind each stream.

## 1. Niche content site with AI-assisted articles

I maintain a content site in a narrow B2B niche. The site earns money through display ads and affiliate links to software tools.

**Tools**
- WordPress hosted on a $12/month VPS
- OpenAI API (GPT-4) for drafting
- Perplexity API for source research
- Make (formerly Integromat) for workflow automation
- Google Sheets as the content queue

**Workflow**
1. I keep a Google Sheet with a list of keywords and target publication dates.
2. Make watches the sheet for new rows.
3. When a row is added, Make calls Perplexity to gather recent source material on the topic.
4. The research is passed to the OpenAI API with a prompt that outlines article structure, tone, and internal linking rules.
5. The output is pushed to WordPress as a draft post.
6. I spend about ten minutes editing the draft, adding images, and hitting publish.

**Numbers**
- The site averages 15,000 monthly visitors.
- It earns roughly $600 per month between ads and affiliate commissions.
- Ongoing maintenance is about two hours per week, mostly editing and keyword research.

## 2. API wrapper micro-product

I built a single-purpose tool that solves one problem: grading resumes against job descriptions. Users upload a PDF, paste a job description, and receive a score with improvement suggestions.

**Tools**
- Next.js frontend hosted on Vercel (free tier)
- OpenAI API for text extraction and analysis
- Stripe for one-time payments
- Supabase for storing job descriptions and results

**Build steps**
1. Create a Next.js page with a file upload input and a text area for the job description.
2. Add an API route that receives the PDF, extracts text, and sends both texts to the OpenAI API with a scoring rubric.
3. Return a JSON response with a score from 1 to 100 and three bullet-point suggestions.
4. Connect Stripe Checkout so users pay $9 per report before seeing results.
5. Deploy to Vercel and link a custom domain.

**Numbers**
- Development took one weekend.
- The product earns between $300 and $500 per month with almost no support overhead.
- The only recurring cost is the OpenAI API usage, which runs about $40 per month at current volume.

## 3. Digital products with AI drafting

I sell templates and short guides for developers through Gumroad. AI handles the first draft of the copy, the email sequence, and the FAQ section.

**Tools**
- OpenAI API for drafting product copy and email sequences
- Canva for layout and PDF export
- Gumroad for product delivery and payments
- Make for sending post-purchase emails

**Workflow**
1. I outline a product, such as a React component library or a SQL interview checklist.
2. I use the OpenAI API to generate the introduction, feature descriptions, and email onboarding sequence.
3. I paste the copy into Canva, design the PDF, and upload it to Gumroad.
4. Make watches Gumroad for new sales and triggers a welcome email with the download link.

**Numbers**
- Each product takes about four hours to produce from idea to listing.
- The catalog earns roughly $400 per month across five products.
-
