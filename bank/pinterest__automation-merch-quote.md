# Automation merch quote

# How I Automate Quote Generation for Print-on-Demand Merch (And Where It Still Falls Short)

I've been running a print-on-demand shop since 2019. For the first two years, I wrote every quote by hand—staring at a blank Notion page, cycling through Pinterest boards, second-guessing whether "hustle harder" was too played out. It took me 45 minutes per design just to settle on text.

Then I built a system that cuts that to under four minutes. Here's the exact setup.

## The Stack

**Primary tool:** Airtable + Make (formerly Integromat) + OpenAI API  
**Secondary:** Google Sheets for bulk review, Canva API for auto-placement  
**Cost:** ~$12/month in API calls at my volume (200–300 quotes/month)

## The Workflow

### 1. Niche Tagging in Airtable
Every design gets a record with these fields:
- `Niche` (single select: stoicism, gym, nursing, coding, etc.)
- `Tone` (single select: sarcastic, motivational, dark humor, minimalist)
- `Format` (single select: chest print, mug wrap, sticker, tote)
- `Character_Limit` (number: 180 for tees, 40 for mugs, 2200 for description)

I have 47 niches tagged. Adding a new one takes 30 seconds.

### 2. Prompt Template (Stored in Airtable, Not Hardcoded)
```
Write {Character_Limit} characters or fewer for a {Format} design.
Niche: {Niche}
Tone: {Tone}
Constraints:
- No clichés from the attached blocklist
- Must pass trademark check (no "Just Do It" structures)
- Include one concrete image or sensory detail
- No questions. No exclamation points.
- Output ONLY the quote text.
```

The blocklist lives in a separate table—currently 237 phrases like "good vibes only," "blessed," "mama bear," "level up." I update it quarterly when I see saturation in search results.

### 3. Make Scenario
Trigger: New Airtable record with `Status = "Ready for Quote"`

Steps:
1. Pull niche, tone, format, character limit
2. Pull blocklist (concatenated, comma-separated)
3. Call OpenAI (gpt-4o-mini, temperature 0.7, max_tokens = character_limit / 3)
4. Write result to `Raw_Quote` field
5. Run trademark regex (USPTO bulk download, updated monthly) → flag if match
6. Run profanity/brand filter (custom wordlist)
7. Set `Status = "Needs Review"`

Total runtime: 11 seconds per record. Batch of 50 completes in ~9 minutes.

### 4. Human Review (The Part I Won't Automate)
I open the Google Sheet synced from Airtable. Filter `Status = "Needs Review."` I read each quote aloud. If it sounds like something I'd actually say to a friend in that niche, I change status to `Approved`. If not, I edit in-cell and mark `Approved`.

Average approval rate: 68%. The other 32% get one-line edits—usually removing a filler word or swapping "journey" for "grind."

### 5. Auto-Placement via Canva API
Approved quotes trigger a second Make scenario:
1. Pull quote + niche
2. Select template from niche-specific Canva folder (I maintain 12 templates per niche)
3. Inject text, auto-fit font size, center vertically
4. Export PNG → upload to Printful via API
5. Create draft product in Shopify

This step is fragile. Canva's API doesn't expose text overflow handling well. I lose ~3% of designs to cutoff text and have to re-run manually.

## Numbers That Matter

| Metric | Before Automation | After |
|--------|-------------------|-------|
| Time per quote | 45 min | 3.5 min (including review) |
| Quotes/month | 40 | 280 |
| Designs live | 120 | 1,100 |
| Monthly revenue | $1,200 | $8,400 |
| Trademark strikes | 2/year | 0 since implementation |

## The Honest Limitation

**The system cannot write niche-specific inside jokes.**

I tried. I fed it 500 nursing-shift anecdotes, 300 dev-ops war stories, 200 gym-floor moments. The output feels like a LinkedIn thought-leadership post written by an alien. The quotes that sell—the ones customers screenshot and tag friends in—come from me scrolling r/nursing at 11 PM and writing "I've memorized the beep pattern of every IV pump in this hospital."

Automation handles structure, constraints, volume, and compliance. It cannot replace the specific observational detail that makes a stranger feel seen.

## What I'd Change If Starting Over

I'd build the blocklist as a shared Notion database with my two VA reviewers instead of keeping it in Airtable. Version control on "cliché" decisions would save the quarterly "wait, did we ban 'grindset' already?" arguments.

---

**File this under:** `workflows/merch-quote-automation.md`  
**Last stress-tested:** 500 quotes in a single batch—API held, Canva choked on 14.  
**Next experiment:** Fine-tuning a 4o-mini LoRA on my 3,000 approved quotes to see if approval rate breaks 80%.
