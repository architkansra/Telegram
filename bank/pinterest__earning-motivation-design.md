# Earning motivation design

# Earning Motivation Design: A Pin That Keeps On Giving

When I first started designing pins for a learning platform, I realized that the visual cue for earning—those bright badges, progress bars, and reward icons—could be the difference between a user scrolling past and a user clicking through. Below is my step‑by‑step recipe for creating a design that turns effort into a tangible, motivating reward.

---

## 1. Define the Reward Structure

1. **Choose a Tier System**  
   * **Bronze** – 0–49 points  
   * **Silver** – 50–99 points  
   * **Gold** – 100–149 points  
   * **Platinum** – 150+ points  

2. **Assign Visual Symbols**  
   * Bronze: simple gold‑colored star  
   * Silver: silver circle with a subtle gradient  
   * Gold: shiny gold crown  
   * Platinum: platinum‑shaded diamond  

3. **Create a “Progress” Counter**  
   * Use a circular progress ring that fills proportionally to the current point total.

---

## 2. Pick the Right Tools

| Tool | Why It Works | Key Feature |
|------|--------------|-------------|
| **Canva Pro** | Easy drag‑and‑drop, pre‑made templates | Smart Resize |
| **Figma** | Collaborative, component library | Vector editing |
| **Adobe Illustrator** | Precise control over gradients | Pen tool for custom shapes |
| **Sketch** | Native macOS, great symbol library | Artboard scaling |

I usually start in Figma because the component system lets me update all tiers at once. After finalizing, I export in PNG (300 dpi) and SVG for scalability.

---

## 3. Layout the Pin

1. **Background**  
   * Light pastel gradient (e.g., #f6f7f8 → #e0e4e9) to keep the focus on the reward.  
2. **Central Element** – The reward icon (e.g., gold crown).  
   * Size: 120 px × 120 px, centered.  
3. **Progress Ring** – Encircles the icon.  
   * Stroke width: 10 px, color changes from gray (#cccccc) to the tier color as points accumulate.  
4. **Text**  
   * Title: “Earn a Gold Badge!” – 24 px, bold.  
   * Sub‑text: “Collect 100 points to unlock.” – 16 px, regular.  
5. **Call‑to‑Action**  
   * “Start Learning →” button at the bottom, 40 px height, rounded corners.

---

## 4. Add Motion (Optional)

If the platform supports animated pins:

1. **Create a 10‑frame GIF** where the progress ring gradually fills.  
2. **Use After Effects** with the Bodymovin plugin to export as a lightweight Lottie JSON.  
3. Embed the Lottie file on the learning platform; it keeps the pin interactive without re‑loading.

---

## 5. Test Across Devices

| Device | Resolution | Test Points |
|--------|------------|-------------|
| Desktop | 1920 × 1080 | Pin loads under 200 ms, colors stay consistent. |
| Tablet | 768 × 1024 | Pin scales to 90 % without pixelation. |
| Mobile | 375 × 667 | Pin remains legible; CTA button tappable. |

Use **Pinterest’s Preview Tool** to verify that the pin’s height remains within the 600 px limit and the text doesn’t get clipped.

---

## 6. One Honest Trade‑Off

While a vibrant gradient background makes the pin pop, it can slow down load times on low‑bandwidth connections. If you notice a spike in bounce rates, consider switching to a flat color or a subtle texture that still offers visual interest but is lighter to download.

---

## 7. Final Checklist

- [ ] Reward tiers clearly defined and visually distinct.  
- [ ] All assets exported in PNG (300 dpi) and SVG.  
- [ ] Pin dimensions: 1000 × 1500 px.  
- [ ] Text legible at 50 % zoom.  
- [ ] CTA button functional and visible.  
- [ ] Responsive layout passes device tests.  
- [ ] Load time < 3 seconds on average connection.

---

With this design framework, you’ll create a Pinterest pin that not only looks professional but also drives users to engage, earn, and keep coming back for more. Happy designing!
