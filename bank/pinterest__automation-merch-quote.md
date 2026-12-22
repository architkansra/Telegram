# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I used to spend three hours hand-lettering a single quote for a mug. Now my pipeline spits out fifty usable designs in forty-five minutes. The difference isn't magic—it's a specific workflow I built after burning through $2,300 on designs that never sold.

## The Core Problem

Quote merch lives or dies on two things: the text must be readable at thumbnail size, and the layout must feel intentional, not templated. Most automation fails the second test. It centers everything, picks a random script font, calls it done. Buyers scroll past.

## My Stack

**Text generation:** I keep a Notion database of 200+ quotes I've personally vetted—public domain, verified attribution, or my own writing. Each entry tags tone (stoic, funny, gritty), character count, and target niche. No AI generation here. The curation *is* the moat.

**Layout engine:** Photopea (free, browser-based Photoshop clone) driven by a 200-line JavaScript script I wrote. It reads a CSV export from Notion, applies one of twelve layout templates I designed, and outputs PNGs at 4500×5400 px for Merch by Amazon, 3000×3000 for Redbubble, 2400×3200 for Etsy digital downloads.

**Font system:** Twelve paid fonts ($180 total, one-time) loaded locally. Each template locks to a specific font-weight combo. No runtime font selection—that's how you get kerning disasters.

**QC pass:** A second script flags any output where text exceeds 92% canvas width, line height drops below 1.15, or contrast ratio falls under 4.5:1. About 8% get flagged. I fix those manually. Takes ten minutes per batch.

## The Numbers

- **Setup time:** 6 hours (script writing + template design + font licensing)
- **Per-batch time:** 45 minutes for 50 designs across 3 platforms
- **Cost per design:** $0.04 (amortized font cost + electricity)
- **Rejection rate:** 3% platform rejection (mostly trademark flags on quotes I thought were public domain)
- **Monthly revenue from this pipeline:** $1,100–$1,800 depending on Q4

## The Trade-Off

**You lose serendipity.** Hand-lettering forces micro-decisions—tilting a word, stretching an ascender, adding a flourish—that occasionally create a bestseller. My templates never produce those happy accidents. I accept this because the volume math works: 50 decent designs beat 3 great ones when you're playing the long tail.

## One Practical Tip

Build your templates in Photopea first, *then* reverse-engineer the script. The DOM structure is messy. If you script blind, you'll fight coordinate systems for weeks. Save each template as a .psd with named layer groups ("quote_text", "author_line", "accent_top", "accent_bottom"). The script just swaps text content and exports.

## What I'd Change Next

I'm testing a Figma-to-Photopea bridge so I can design templates visually and export the layer structure as JSON. Currently adding a new layout takes 90 minutes of manual coordinate measuring. That's the bottleneck.
