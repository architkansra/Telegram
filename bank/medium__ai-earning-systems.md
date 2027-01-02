# AI earning systems

# How I Built Three AI Earning Systems That Each Pay for Themselves

Most people treat AI like a smarter search engine. I treated it like a junior employee with no sleep schedule and an attitude problem about context windows. The difference is the difference between a $20 subscription and a $200–$600 monthly line item that covers its own costs and then some.

None of these systems is a "passive income" fantasy. All three need weekly attention. But they are repeatable, they are boring in the good way, and I built each one with tools you can subscribe to this afternoon.

## System 1: A Notion Template Shop on Gumroad

**What it is:** Niche Notion templates for freelance creatives — client onboarding, content calendars, invoice trackers. Sold as one-time downloads.

**The AI part:** I used Claude to draft the template copy and structure, and Midjourney to generate cover images. The actual Notion build was manual, about four hours per template.

**The numbers:** Five templates priced between $9 and $24. Average month: 22–35 sales, roughly $180–$320. Costs run about $40 (Midjourney + Gumroad fees + a $5 domain redirect). Net is usually $140–$280.

**The steps:**

1. Pick one narrow audience. "Freelance graphic designers" beats "productivity." Narrower niches convert better because the copy can name their actual pain.
2. Build three templates, not ten. I made five and three of them carry all the revenue. More SKUs diluted attention.
3. Generate 20 cover variants in Midjourney with the same style prompt, then pick the three that look like they belong in the same store. Consistency matters more than quality.
4. Write the listing copy with AI, then edit it by hand. AI defaults to hype. Buyers of $14 templates want specifics: "tracks 3 revenue streams, auto-calculates quarterly tax set-aside."
5. Drive traffic with three Pinterest pins per template per week. Boring. Effective. Pinterest is where template buyers already shop.

**Trade-off:** Templates decay. A template that sells in month one goes stale by month four. I refresh one template every two weeks — new cover, tweaked copy, added section. Skip that and revenue halves within a quarter.

## System 2: Fiverr Automation Builds with n8n

**What it is:** Custom workflow builds for small business owners. The common request: "I get leads from a form and I want them sorted, summarized, and replied to automatically."

**The AI part:** n8n handles the plumbing (webhooks, branching, error handling). OpenAI's API handles the thinking (classify the lead, draft a reply in the client's voice, flag anything weird). I write the prompts; the client never touches them.

**The numbers:** Builds priced $150–$400 depending on complexity. Maintenance retainer of $40–$60/month for monitoring and prompt tweaks. I take on two to three new builds a month and retain about eight clients on maintenance. Gross monthly from this system: $450–$700. Costs: $5 VPS running n8n, roughly $8–$15 in API calls.

**The steps:**

1. Standardize on one stack. n8n self-hosted on a $5 VPS, OpenAI API, Typeform or Tally for intake. Every new tool you add is a future support
