# AI agents tee design

# Designing T‑Shirt Graphics with AI Agents: A Practical Workflow

I’ve been running a small print‑on‑demand shop for a few years, and the biggest time sink used to be the artwork. When AI image generators became reliable enough for commercial use, I built a repeatable pipeline that lets me go from idea to a ready‑to‑list tee in under an hour. Below is the exact process I follow, the tools I rely on, and the one trade‑off I still wrestle with.

---

## 1. Define the niche and the brief

| Step | What I do | Why it matters |
|------|-----------|----------------|
| **Niche research** | Pull the top 20 best‑selling designs on Redbubble for a target keyword (e.g., “retro camping”). | Guarantees the concept has proven demand. |
| **Brief sheet** | Write a one‑page brief: theme, color palette (hex codes), style keywords (vector, flat, distressed), and any required text. | Keeps the prompt focused and reduces wasted generations. |

*Typical brief size:* 150‑200 words, 5‑7 style keywords, 3‑4 hex colors.

---

## 2. Prompt engineering for the base artwork

I use **Midjourney v6** (or **Stable Diffusion XL** when I need full control) because the default aspect ratio matches a standard tee print area (4500 × 5400 px at 300 dpi).

**Prompt template**

```
/imagine prompt: [theme] illustration, [style keywords], color palette #HEX1 #HEX2 #HEX3, vector clean lines, no text, --ar 5:6 --v 6 --q 2 --stylize 750
```

- `--ar 5:6` gives the 4500 × 5400 canvas.
- `--q 2` raises quality.
- `--stylize 750` pushes artistic flair without losing readability.

**Iteration loop**

1. Generate **4** variations.
2. Pick the two strongest.
3. Run **“vary (region)”** on each to tweak problematic areas (e.g., overly detailed background).
4. Upscale the final pick with **“upscale (2x)”** → 9000 × 10800 px.
5. Down‑sample to 4500 × 5400 px in Photoshop (bicubic sharper) for the final print file.

*Result:* 2‑3 polished PNGs per design, each under 25 MB.

---

## 3. Add typography and layout (if needed)

AI generators still struggle with clean, editable text. I handle type in **Affinity Designer**:

1. Import the upscaled PNG.
2. Create a text layer with the exact copy from the brief.
3. Use a **single‑weight sans‑serif** (e.g., **Inter Bold**, 120 pt) for readability at 12‑inch width.
4. Apply a subtle **distress mask** (10 % opacity) to match the illustration style.
5. Export a **print‑ready PDF** (CMYK, 300 dpi, 0.125 in bleed).

---

## 4. Mock‑up generation for Pinterest pins

Pinterest traffic converts best with lifestyle mock‑ups. I use **Placeit** (API) to batch‑produce 3‑4 angles:

| Mock‑up | Settings |
|--------|----------|
| Front flat lay | 1200 × 1500 px, white background |
| Model wearing tee (side) | 1200 × 1500 px, neutral studio lighting |
| Close‑up texture | 1200 × 1500 px, 2× zoom on graphic |
| Flat‑lay with accessories | 1200 × 1500 px, complementary props (e.g., coffee mug) |

All mock‑ups are saved as **JPEG 85 %** for fast pin loading.

---

## 5. Listing on the print‑on‑demand platform

I push the PDF to **Printful** via their API (batch of 10 designs per call). The product template:

- **Product:** Unisex Staple T‑Shirt (Bella+Canvas 3001)
- **Colors:** 5 core colors (Black, Navy, Heather Grey, White, Olive)
- **Sizes:** XS‑3XL
- **Pricing:** Base $13.50 → retail $24.99 (≈85 % margin)

Metadata fields filled automatically from the brief:

- **Title:** “Retro Camping Van Illustration – Vintage Outdoor Tee”
- **Tags:** 12‑15 long‑tail keywords (e.g., “vintage camping shirt”, “retro van graphic tee”)
- **Description:** 150‑word copy written once and templated.

---

## 6. Pin creation and scheduling

Using **Tailwind** (or the native Pinterest scheduler), I create a pin per mock‑up:

- **Pin title:** Same as product title.
- **Pin description:** First 2 sentences of product description + 3‑4 hashtags.
- **Link:** Direct product URL.
- **Board:** Niche‑specific board (e.g., “Vintage Outdoor Apparel”).

I schedule **4 pins per design** over a 2‑week window, then recycle the best‑performing pin into a “Best Sellers” board.

---

## 7. Performance tracking (evergreen)

A simple Google Sheet logs:

| Design | Impressions | Clicks | CTR | Orders | Revenue |
|--------|-------------|--------|-----|--------|---------|
| Retro Camping Van | 12 400 | 312 | 2.5 % | 18 | $449.82 |

I review the sheet monthly; designs under 1 % CTR get a new mock‑up or a price test.

---

## The
