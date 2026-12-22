# Automation merch quote

# How I Automate Quote Merch Designs Without Losing My Mind

I used to spend three hours on a single quote design. Pick the font. Adjust the kerning. Center the text. Realize it looks off on a mug versus a tee. Start over. After the fiftieth design, I built a system that cuts that to twelve minutes. Here's exactly how.

## The Stack That Actually Works

**Canva Pro** ($12.99/month) for the design engine. **Airtable** (free tier) as the quote database. **Make.com** (formerly Integromat, $9/month for 10k operations) to connect them. **Printful** or **Printify** for fulfillment. That's the whole stack—under $25/month before sales.

I tried Zapier first. It chokes on Canva's API limits. Make handles the batching natively.

## The Airtable Base Structure

One table: `Quotes`. Fields:

- `Quote Text` (long text)
- `Author` (single line)
- `Niche` (single select: stoicism, gym, dev humor, mom life, etc.)
- `Character Count` (formula: `LEN({Quote Text})`)
- `Status` (single select: Draft, Approved, Generating, Done)
- `Canva Template ID` (single line—more on this)
- `Output Folder` (attachment)

I keep quotes under 180 characters. Longer ones break mobile previews on Etsy and Amazon. The formula field flags anything over automatically.

## Building the Canva Templates

Create one master template per product type. I have six: unisex tee, women's fitted, mug, poster, tote, phone case. Each template gets a unique ID from the URL—looks like `DAFxYzK7mNQ`.

Critical setup inside each template:
- Text box locked to center alignment
- Max width set to 85% of safe zone
- Font size locked at 72pt with "shrink text on overflow" enabled
- Two text layers: one for quote, one for author (smaller, italic, 24pt)
- Background set to transparent

Save each as a **Brand Template** in Canva, not a regular design. Brand Templates accept variable data via API. Regular designs don't.

## The Make Scenario

**Trigger:** Airtable > Watch Records > Filter: `Status = Approved`

**Iterator:** Split into one bundle per product type (6 iterations)

**Router:** For each product type, pull the corresponding Canva Template ID from a lookup table in Airtable (separate `Templates` table)

**Canva Module:** Create Design from Template
- Template ID: from router
- Data: `{{quote}}` → quote text layer, `{{author}}` → author layer

**Canva Module:** Export Design
- Format: PNG, 300 DPI, transparent background
- Save to: Google Drive folder named by niche

**Airtable Module:** Update Record
- Status: Done
- Attach exported files to `Output Folder`

**Error Handler:** If Canva returns 429 (rate limit), wait 60 seconds, retry once. If it fails again, set Status to `Error` and send me a Slack notification.

The scenario runs every 15 minutes. Processes ~40 quotes/hour on the $9 Make plan.

## The Bottleneck Nobody Mentions

**Mockups.** The automation stops at flat PNGs. You still need lifestyle mockups for listings. I use Placeit's API for this, but it adds $0.15/image and the lighting never matches across product types. I batch mockups manually on Sunday nights—two hours for 200 designs. It's the only part I haven't cracked.

If you skip mockups and list flat designs, conversion drops 40% in my testing. Customers need to see the quote *on* the body.

## Quality Control That Scales

Every 50th design, I manually spot-check:
- Author name spelling (Canva's API occasionally drops accent marks)
- Line breaks on weird character counts
- Mug wrap alignment (the seam hits differently per supplier)

I built a simple Airtable view filtered to `Status = Done` + `Created Time > 7 days ago` + random sort. Click through 10, flag issues, fix the template.

## The Numbers

- Setup time: 6 hours (templates + scenario + Airtable)
- Ongoing: 30 minutes/week adding quotes
- Output: 200+ unique designs/week
- Cost per design: $0.03 (Make operations + Canva Pro amortized)
- Best month: $4,200 profit on 1,100 orders
- Worst month: $380 (Q1 slump, same catalog)

The system doesn't write good quotes. I still curate those manually from books, podcasts, Reddit threads. Automation handles the *execution*, not the *taste*. That's the line.
