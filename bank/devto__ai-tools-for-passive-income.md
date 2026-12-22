# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And Where It Actually Failed)

I've spent the last eighteen months testing AI tools to build income streams that don't require my daily attention. Two work. One doesn't. Here's the breakdown.

## The Stack That Actually Pays

### 1. Digital Templates on Gumroad — $340/month average

**Tools:** ChatGPT (GPT-4), Canva, Notion

**Workflow:**
1. I identify a specific problem in a niche I know (freelance developers, Notion power users, Airtable builders)
2. Prompt GPT-4: "Create a comprehensive Notion template for freelance developers to track clients, invoices, and project scope. Include databases for clients, projects, invoices, and a dashboard with revenue tracking. Output the structure as a bullet list I can build in Notion."
3. Build the template in Notion (2-3 hours)
4. Design the sales page graphics in Canva using their "Social Media" templates — 1080x1080 for Instagram, 1200x628 for Twitter cards
5. List on Gumroad with a "pay what you want" minimum of $15

**Numbers:** 23 templates created. 7 sell consistently. Top performer: "Client Portal OS" at $47, 12 sales/month. Worst: "Content Calendar for Podcasters" at $19, 0 sales in 4 months.

**The catch:** You need an audience or SEO traffic. I got lucky — one template ranked #2 for "Notion freelance template" on Google. That single ranking drives 60% of revenue.

### 2. Micro-SaaS Chrome Extension — $1,200/month

**Tools:** GitHub Copilot, Cursor, Chrome Web Store, Stripe

**The product:** A browser extension that extracts structured data from any webpage and exports to CSV/JSON/Notion. Built for researchers, lead gen folks, journalists.

**Development timeline:**
- Week 1: Copilot wrote the manifest v3 boilerplate, content scripts, popup UI
- Week 2: Cursor (AI-first IDE) handled the complex DOM traversal logic — "find all elements matching this CSS selector, extract text, handle pagination"
- Week 3: Stripe checkout integration, Chrome Web Store submission (rejected twice for "unclear privacy policy" — fixed with a generated policy page)
- Week 4: Landing page, documentation, first 50 users from Product Hunt launch

**Pricing:** Free tier (10 exports/day), Pro $8/month (unlimited, Notion sync, scheduled exports). 147 Pro users currently.

**Maintenance:** ~3 hours/month. Mostly Chrome store policy updates and occasional selector fixes when sites redesign.

**The catch:** Platform risk. Google could kill manifest v3 extensions or change Web Store policies overnight. I'm building a standalone desktop version (Tauri + Rust) as insurance — but that's active work, not passive.

### 3. AI-Generated Coloring Books on Amazon KDP — $0/month (failed)

**Tools:** Midjourney v6, Canva, Kindle Create

**What I tried:** 40-page coloring books for niche audiences — "Vintage Motorcycle Engines," "Art Nouveau Botanicals," "Brutalist Architecture." Prompt engineering took weeks to get consistent line weights, no shading, print-ready 300 DPI.

**Results after 6 months:** 12 books published. Total royalties: $234. Ad spend: $890. Net loss: $656.

**Why it failed:** Market saturation. Midjourney made it trivial for anyone to generate 50 books/week. Amazon's algorithm buries new listings without reviews. Getting reviews requires sales. Chicken-and-egg problem I couldn't solve without burning more ad budget.

**The honest trade-off:** AI lowered the *creation* barrier to near zero, which destroyed the *distribution* advantage. When everyone can make the product, the moat shifts entirely to marketing — which AI doesn't solve for you.

## The Meta-Pattern

| Stream | Build Time | Monthly Maintenance | Monthly Revenue | Risk |
|--------|------------|---------------------|-----------------|------|
| Templates | 20 hrs total | 1 hr | $340 | SEO dependency |
| Extension | 80 hrs | 3 hrs | $1,200 | Platform risk |
| KDP | 120 hrs | 10 hrs | -$110/mo | Market saturation |

**What separates the winners:** Distribution moats I already owned (SEO ranking, Chrome Web Store presence) or could build once (Product Hunt launch, email list). AI accelerated *creation* but didn't invent distribution.

## What I'd Do Differently

Start with distribution. Before writing a line of code or prompting an image, answer: "How will the first 100 customers find this without me manually recruiting them?"

If the answer is "I'll figure it out later," the project goes in the graveyard with the coloring books.

---

**Tools I actually pay for:** Cursor Pro ($20/mo), ChatGPT Plus ($20/mo), Midjourney Pro ($60/mo — cancelled after KDP failure), Canva Pro ($120/yr), Gumroad (10% + $0.30), Chrome Web Store ($5 one-time), Stripe (2.9% + $0.30).

**Total tool cost:** ~$65/month. ROI positive since month three.
