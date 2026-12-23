# AI agents tee design

# Designing AI‑Agent Themed T‑Shirts That Sell on Pinterest  

I’ve been turning AI‑generated concepts into printable tee designs for a few years now, and Pinterest remains the most reliable traffic source for my shop. Below is the exact workflow I follow from idea to a pin that consistently drives sales.

## 1. Niche research – 30 minutes, 5‑7 keywords  
1. Open Pinterest’s search bar and type “AI agent”, “machine learning tee”, “robot illustration shirt”.  
2. Pull the top 20 pins, note the color palettes, typography styles, and tag phrasing.  
3. Export the keyword list into a spreadsheet; I keep 5‑7 high‑volume, low‑competition terms (e.g., “neural network graphic tee”, “autonomous agent art”).  

## 2. Concept generation – 3‑5 distinct directions  
| Direction | Core visual | Target keyword |
|-----------|-------------|----------------|
| Minimal line‑art agent | Single continuous line forming a stylized robot head | “minimal AI tee” |
| Retro‑futuristic dashboard | Vintage CRT screen with scrolling code | “retro AI shirt” |
| Abstract data flow | Swirling particles forming a neural net | “data science apparel” |
| Character mascot | Friendly anthropomorphic bot with accessories | “cute AI agent tee” |
| Typographic focus | Bold “AGENT” lettering with circuit accents | “typography AI shirt” |

I sketch each direction on paper (5 minutes each) before moving to AI.

## 3. Prompt engineering – 10‑15 variations per direction  
Using Midjourney v6 (or DALL·E 3) I run a batch of prompts. Example for the minimal line‑art direction:

```
/imagine prompt: minimal continuous line drawing of a friendly AI agent head, single stroke, black on white, vector‑ready, --ar 1:1 --stylize 250 --v 6
```

I vary:
- **Stroke weight** (thin, medium, bold)  
- **Background** (white, off‑white, subtle grid)  
- **Add‑ons** (tiny circuit nodes, subtle glow)  

Each batch yields 4 images; I keep the 2‑3 that cleanly separate from the background.

## 4. Vector cleanup – 15‑20 minutes per design  
AI output is raster. I import the chosen PNG into **Adobe Illustrator** (or **Inkscape** for a free route) and:
1. **Image Trace** → “Black & White Logo”, 2‑color threshold.  
2. **Expand**, then **Simplify** (Curve Precision 98 %).  
3. Remove stray points, unify stroke width (usually 2 pt for screen‑print).  
4. Create a **spot‑color swatch** (PANTONE 7541 C for navy, 123 C for teal) for print consistency.

*Limitation*: Complex gradients or fine shading from the AI often break during tracing, forcing a manual redraw. I budget an extra 10 minutes per design for this.

## 5. Color palette lock – 2‑3 palettes per design  
I build palettes in **Coolors.co** using the brand’s primary colors plus two accent shades. Example for the retro‑futuristic dashboard:

| Palette | Hex | Use |
|---------|-----|-----|
| Primary | #0B1D3A | Shirt base (dark navy) |
| Accent 1 | #E8A838 | CRT glow |
| Accent 2 | #FFFFFF | Text & line work |
| Accent 3 | #00FFAA | Data‑flow highlights |

I export each palette as an ASE file for quick swatch loading.

## 6. Mock‑up creation – 5‑7 pins per design  
Using **Placeit** (or **Smartmockups**) I generate:
- Front‑view flat lay (1080 × 1080 px)  
- Lifestyle model (1080 × 1350 px)  
- Close‑up detail (1080 × 1080 px)  

I keep the file naming convention: `designName_variant_colorMockup.jpg`. This makes bulk upload to Pinterest painless.

## 7. Pin SEO – title, description, hashtags  
**Title** (max 100 chars):  
`Minimal AI Agent Line‑Art Tee – Navy & Teal – Print‑Ready Vector`

**Description** (≈ 300 chars, keyword‑rich, natural):  
`Grab this clean, single‑stroke AI agent graphic printed on a soft‑touch navy tee. Vector‑ready artwork ensures crisp screen‑print results. Perfect for data scientists, developers, or anyone who loves minimal tech style. #AIapparel #MinimalDesign #TechFashion`

**Hashtags** (5‑7): `#AItee #MachineLearningFashion #VectorArt #ScreenPrintReady #TechWear #PinterestFinds`

## 8. Board strategy – 3 boards, 5‑7 pins each  
1. **AI & Tech Apparel** – broad audience  
2. **Minimal Graphic Tees** – design‑focused followers  
3. **Print‑Ready Vector Art** – attracts designers & sellers  

I pin each mockup to all three boards, spacing them 2‑3 days apart using **Tailwind** (or manual scheduling).  

## 9. Performance tracking – 30‑day test window  
Metrics I watch in Pinterest Analytics:
- **Impressions** > 5 k per pin  
- **Outbound clicks** > 150 per pin  
- **Save rate** > 2 %  

If a design falls below these thresholds after 30 days, I retire the pin set and iterate on the prompt (step 3) or palette (step 5).

## 10.
