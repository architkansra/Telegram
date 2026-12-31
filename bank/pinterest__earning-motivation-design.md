# Earning motivation design

# Designing Pins That Actually Convert: My Earning-Motivation Framework

I've designed over 3,000 pins for affiliate funnels, digital product launches, and course waitlists. The ones that earn share a specific visual architecture. Here's the breakdown I use every time I open Figma.

## The Core Structure: Three Layers

**Layer 1 — The Hook (0.8 seconds)**
Top 15% of the pin. One number, one outcome, zero fluff.
- "$4,200/mo from one digital template"
- "3 hours/week → $1,800 side income"
- "0 to 500 email subs in 14 days"

Font: Inter Bold, 48pt minimum. Color: #1a1a2e on #f5f0e8 background. No script fonts. Ever.

**Layer 2 — The Proof Strip (middle 40%)**
Horizontal bar with three micro-metrics. Real screenshots, cropped tight.
- Stripe dashboard: $347.50 / day
- ConvertKit: 2,140 subscribers
- Google Analytics: 12,400 sessions / month

Each metric gets 32px height. Rounded corners 8px. Opacity 0.9 on hover state for video pins.

**Layer 3 — The Mechanism Tease (bottom 25%)**
One sentence. "The Notion system that auto-generates pitch decks." "The Pinterest SEO checklist I use before every pin." No "learn how" or "discover." Just the what.

CTA button: "Get the Template" — #e85d04 fill, white text, 16px Inter Medium, 12px padding 24px. Arrow right icon (lucide, 18px).

## Color System That Tests Well

| Purpose | Hex | Usage |
|---------|-----|-------|
| Background | #fdfbf7 | 85% of pins |
| Accent warm | #e85d04 | CTA, hook numbers |
| Accent cool | #2a6f97 | Proof strip borders |
| Text primary | #1a1a2e | All body copy |
| Text muted | #6b6b7a | Source labels |

I avoid pure white (#ffffff) — it vibrates on mobile. Pure black (#000000) feels harsh. The off-whites and near-blacks keep people looking 0.3 seconds longer per heatmap test.

## Typography Hierarchy (Locked)

```
Hook:        Inter Bold 52pt / 1.1 leading
Sub-hook:    Inter Medium 28pt / 1.3 leading
Proof nums:  JetBrains Mono 36pt / 1.0 leading
Proof labels: Inter Regular 14pt / 1.4 leading
Mechanism:   Inter Regular 20pt / 1.5 leading
CTA:         Inter Medium 16pt / 1.0 leading
```

JetBrains Mono for numbers creates instant credibility. It signals "data" before the brain reads the digits.

## My Production Workflow (15 minutes/pin)

1. **Duplicate master template** — Figma file with all layers named, auto-layout enabled
2. **Swap hook data** — Type new numbers, adjust line breaks manually
3. **Drop proof screenshots** — Cmd+Shift+K, replace image, crop to 3:1 ratio
4. **Rewrite mechanism line** — Keep under 90 characters
5. **Export** — 1000x1500px PNG (standard), 1000x2000px PNG (tall), 1080x1920px MP4 (video loop, 6 seconds)
6. **Name file** — `affiliate_notion-template_hook-4200mo_v01.png`

Batch in sets of 12. Test 4 hooks × 3 proof variations × 1 mechanism.

## The Limitation I Don't Hide

This framework fails for **low-ticket physical products** ($15–$40). The "big number" hook feels disconnected from a $27 planner. For those, I swap Layer 1 to lifestyle outcome ("Meal prep done in 20 minutes") and Layer 2 to social proof (3-star review highlight + "2,400 sold"). Conversion drops 40% vs. digital funnels, but it's the only version that doesn't lose money on ad spend.

---

**Tool stack:** Figma (free tier), Photopea for screenshot cleanup, Tailwind CSS color generator for palette consistency, Pinterest Analytics + UTM parameters for tracking. No Canva — auto-layout breaks on complex proof strips.
