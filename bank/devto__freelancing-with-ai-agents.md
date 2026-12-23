# Freelancing with AI agents

# I Freelance With AI Agents. Here's What Actually Works.

Six months ago I lost a retainer because my client realized I was spending four hours a day copy-pasting between Notion, Gmail, and a spreadsheet. They didn't fire me for using AI — they fired me for being slow. That stung enough that I rebuilt my whole practice around agents instead of chat windows. This is the playbook I wish someone had handed me then.

## What "freelancing with AI agents" actually means

It does not mean asking ChatGPT to write your deliverables. That's a party trick, and clients can smell it.

It means building small, boring automations that do the mechanical parts of a job — the parts you'd never bill a client for if you were honest — and charging for the judgment on top. An agent is just a loop: trigger, think, act, verify. Freelance work is full of loops. Invoice reminders. Content repurposing. Lead research. Report drafting. Each one is a candidate.

## The stack I actually use

I'm not going to pretend there's one right tool. There isn't. But here's what's in my daily loop:

- **Claude** for reasoning-heavy steps (classification, drafting with constraints, extracting structured data from messy text). I use the API, not the chat UI, because I need deterministic-ish outputs with a system prompt I control.
- **n8n** as the glue. Self-hosted on a $5/month VPS. It's slower to set up than Zapier and roughly ten times cheaper at volume. I tried Make; it's fine, but the debugging story in n8n is better for anything with branches.
- **Firecrawl** for scraping when I need clean markdown from a client's competitor pages. I used to write BeautifulSoup scripts. I do not miss them.
- **Notion** as the client-facing deliverable layer. Clients don't want to log into your agent dashboard. They want a doc that updates itself.

Total infra cost: about $40/month. That number matters because it's the floor on what I can profitably take on.

## A real workflow with real numbers

One client pays me $900/month for "competitive monitoring." Before agents, I spent ~6 hours/week doing it manually and hated every minute. Here's the loop now:

1. **Trigger** — n8n runs every Monday 7am. Pulls a list of 14 competitor URLs from a Google Sheet.
2. **Scrape** — Firecrawl fetches each page, returns markdown. ~45 seconds total.
3. **Diff** — a small script compares against last week's snapshot stored in Supabase. Only pages with meaningful change move forward. This step alone cut my LLM costs by ~70%.
4. **Classify** — Claude API call per changed page: "Is this a pricing change, a product launch, a messaging shift, or noise?" Returns JSON.
5. **Draft** — for anything classified as meaningful, Claude writes a 3-paragraph brief in the client's house style, stored in Notion under that competitor's page.
6. **Notify** — Slack message to me with a link. I read it, edit if needed, hit send.

Total runtime: ~3 minutes. My time: ~15 minutes of review. LLM cost: ~$0.80/week.

The client doesn't know it takes 15 minutes. They shouldn't — they're paying for the output and the judgment, not the labor. But I price off value, not hours, and I'm explicit about that in the proposal.

## How I package and price this

Three tiers, because clients like choosing between options more than they like haggling over one:

- **Tier 1: "Done for you, manual"** — $1,500/month. I do the work by hand. Nobody picks this. It exists so Tier 2 looks reasonable.
- **Tier 2: "Agent-assisted"** — $900/month. The loop above. This is where 80% of clients land.
- **Tier 3: "I build it, you run it"** — $2,500 one-time + $150/month infra handoff. Only two clients have taken this. Both were technical founders who wanted ownership.

The decoy tier is not a trick. It's an honest statement of what the work costs without leverage. Tier 2 is cheaper *because* of the agent, and I say so.

## The honest limitation

Here's the part I don't put in proposals. Agents fail on judgment calls that look like judgment calls. A competitor quietly removes a feature from their pricing page and replaces it with a "contact us" — my diff flags it as a pricing change, Claude writes a brief about a price increase, and I send it to the client. Wrong. The feature was sunset, not repriced.

I caught it because I read every brief before sending. The day I stop reading them is the day this whole model breaks. The agent is not the product. My review is the product. If you want to freelance this way, budget 20% of the saved time for verification, not 0%. I've seen people automate themselves into a client complaint in a single week by skipping that step.

## Where to start if you're new to this

Don't build an agent for a client first. Build one for yourself, on a task you currently hate, with a failure mode that costs nothing. Mine was summarizing my own inbox into a daily standup note. It was bad for two weeks. Then it was fine. Then I understood the failure modes well enough to sell the work.

Pick the boring task. Wire the loop. Read every output for a month. Then charge for it.
