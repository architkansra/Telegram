# Automation merch quote

# Building an Automated Pipeline for Quote-Based Merch Pins on Pinterest

Quote-based apparel and mugs remain reliable drivers of organic Pinterest traffic because text is inherently scannable. A user scrolling quickly can digest a punchy four-word phrase in less than half a second. When that phrase resonates, it triggers a save or a click.

To feed an automated print-on-demand catalog without spending hours manually tweaking designs in desktop layout software, I use a headless rendering pipeline. It translates clean string quotes into two distinct assets: a 300 DPI print-ready design file and an optimized 1000x1500 pixel Pinterest pin.

Here is the technical blueprint for the design pin engine, the exact asset layout, and the points where automation requires strict guardrails.

---

## 1. Asset Architecture: The Dual-File Structure

Every entry in my quote database contains three core fields:
* `quote_text` (the copy)
* `author_or_tag` (attribution or niche bucket, such as *Minimalist Stoic* or *Developer Humor*)
* `target_sku` (e.g., black ceramic mug, heavyweight cotton tee, canvas tote)

A headless script processes each record into two synchronized outputs:

1. **The Production Asset (Vector or 4500x5400 PNG):** Transparent background, centered text, strictly black or white depending on the garment color mapping. This asset pushes directly to the print-on-demand provider via API to populate the product listing.
2. **The Pinterest Pin Asset (1000x1500 PNG):** A composite vertical image containing the merch mockup, an enlarged typography preview for mobile readability, and a subtle destination domain watermark.

```
+-----------------------------------+
|            1000 x 1500            |
|                                   |
|   [ 600px: Product Mockup ]       |
|   (Tee/Mug isolated on neutral    |
|    light gray or warm beige)      |
|                                   |
|-----------------------------------|
|                                   |
|   [ 700px: High-Contrast Quote ]  |
|   Dynamic font size: 64px - 96px  |
|   Line height: 1.25               |
|   Contrasting readable block      |
|                                   |
|-----------------------------------|
|   [ 200px: Action & Attribution ] |
|   "Available on heavy cotton"     |
|   domain.com | Brand Mark         |
+-----------------------------------+
```

---

## 2. Dynamic Typesetting with Headless HTML/CSS

While Python’s Pillow library handles basic image manipulation quickly, it struggles with modern typography features like dynamic tracking, clean kerning pairs, and vertical centering. Instead, I use a headless browser instance (via Playwright or Puppeteer) to render an HTML/CSS template to an image buffer.

CSS gives you native flexbox centering, robust web font rendering, and effortless balance control.

### The Template Logic

```html
<!DOCTYPE html>
<html>
<head>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      width: 1000px;
      height: 1500px
