# Automation merch quote

# How I Automate Quote Merch Designs Without Losing My Mind

I used to spend three hours hand-placing text on mugs, shirts, and posters. Now the same batch takes forty minutes. Here's the exact system.

## The Stack That Actually Works

**Design layer:** Figma (free tier) with auto-layout frames set to 4500×5400 px for Printful, 3000×3000 px for Redbubble. I keep a master file with twelve artboards—one per product type.

**Data layer:** Google Sheets. Column A holds the quote. Column B: author. Column C: niche tag (stoicism, gym, coding, parenting). Column D: product SKU. Column E: a checkbox labeled "ready."

**Automation layer:** Make (formerly Integromat). The scenario watches Column E. When checked, it pulls the row, sends quote + author to a Figma plugin via HTTP request, exports PNGs to a Google Drive folder named by SKU, then pings Printful's API to create draft products.

**Upload layer:** Printful for fulfillment, Redbubble and TeePublic for marketplace reach. I use a second Make scenario that watches the Drive folder and pushes to each platform's API with niche-specific tags pre-written in the sheet.

## The Figma Plugin Trick

I wrote a tiny private plugin (fifty lines of TypeScript) that receives JSON, swaps the text node content, toggles the author layer visibility if Column B is blank, and exports all twelve artboards. No manual opening of Figma required. The plugin lives in my team library; the Make scenario calls it via Figma's REST API with a personal access token.

## Numbers That Matter

- **Setup time:** six hours across two weekends
- **Cost/month:** $0 (Make free tier handles 1,000 ops; Figma free; Printful no monthly fee)
- **Throughput:** 200 unique quote products per hour once the sheet is populated
- **Error rate:** ~2% (usually special characters breaking the Figma text node—fixed with a `replace()` in the scenario)

## The Honest Trade-off

You lose per-product artistic judgment. Every design shares the same font hierarchy, spacing, and color logic. If a quote *needs* a line break in a specific spot, or a word deserves emphasis, the system won't know. I keep a "manual override" tab in the sheet for the 5% that matter—those I still open in Figma and tweak by hand.

## Maintenance Rhythm

Every Monday I spend fifteen minutes scanning the "ready" column for fails, re-running the scenario on red rows, and spot-checking three random live listings. That's it. The rest of the week the sheet fills itself via a separate Zapier that pulls from my Notion quote database.

## One Thing I'd Change

I'd build the text-fitting logic inside the plugin instead of relying on Figma's auto-size. Long author names still occasionally push the quote off-canvas on the mug wrap. A `max-width` clamp with ellipsis would save those two weekly manual fixes.
