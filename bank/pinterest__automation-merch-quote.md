# Automation merch quote

# The Merch Automation Quote That Saved My Side Hustle

When I first started automating my merchandise business, I was drowning in manual quotes. Every client wanted something different—some needed basic t-shirt designs, others wanted full print-on-demand packages with custom packaging and shipping. I spent hours copying files, adjusting dimensions, and chasing approvals. That changed when I built a simple automation system that handles 90% of my quoting process.

## My Setup

I run three main tools in sequence:

**Notion API** for client intake forms. Every new request drops into a database with these fields:
- Product type (15 SKUs, each with standard pricing)
- Quantity breakdown 
- Brand color palette requirements
- Special finish requests (embroidery, foil, etc.)
- Turnaround timeline

**Zapier** connects Notion to my **Figma** workspace. When a form submits, Zapier checks the product type against my pricing sheet (I maintain this in Google Sheets with live margin calculations). If it's a standard item, the automation builds a Figma file pre-populated with the correct dimensions and color codes.

**Make.com** (formerly Integromat) handles the heavy lifting for complex requests. It pulls pricing data, applies my tiered discount structure, and generates PDF quotes with embedded images. The system recognizes when a request needs manual review—typically when special finishes exceed $500 or when clients want custom product development.

## The Exact Workflow

Here's what happens from client email to sent quote:

1. **Client emails request** → Forward to my automation inbox
2. **Email parser** extracts key details into Notion form fields
3. **Pricing engine** calculates base costs using my supplier price list (updated monthly)
4. **Figma template** auto-generates with product mockups
5. **PDF quote** compiles with pricing table, timeline, and approval buttons
6. **Send** → Client receives branded PDF within 4 minutes

For standard t-shirt orders (70% of my business), the whole process takes under 5 minutes. Complex branding packages with multiple products can take 20-30 minutes if they need custom consultation.

## Numbers That Matter

My automation handles:
- 45-50 quotes per month
- 90% accuracy on first draft
- Average turnaround: 12 minutes per quote
- Monthly time savings: ~12 hours

The system cost me roughly $800 in initial setup (Figma Pro, Make.com subscription, Zapier premium). I recouped that investment in the first month through faster client responses and being able to take on 3-4 additional projects weekly.

## The Trade-Off

Here's what automation doesn't solve: **creative problem-solving for wildly unusual requests**. When a client wants something that doesn't fit standard categories—a jacket made from recycled parachute material, for example—I still need to research supplier options, get sample pricing, and create custom spec sheets. These outliers take longer than the manual process ever did because I have to build new workflows from scratch.

But those unusual requests represent less than 5% of my business. For everything else, the automation pays for itself every single week.

---

*What's your biggest time-sink in the quoting process? I've seen businesses cut quote prep time by 75% with similar systems.*
