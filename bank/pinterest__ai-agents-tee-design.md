# AI agents tee design

# Designing AI Agent Tee Prints with Precision

I start every tee design by selecting a square canvas sized at 1080 × 1080 pixels in Canva Pro. This resolution balances print quality with file manageability for most screen‑printing vendors.

**Step 1 – Define the concept**  
I write a one‑sentence description of the AI agent I want to portray, focusing on three core attributes: role, personality, and visual hook. For example, “A futuristic courier delivering glowing parcels with a sleek cyber‑aesthetic.”

**Step 2 – Build the prompt**  
I structure the prompt using a fixed format that I have refined over dozens of iterations:  
`[subject] + [action] + [style reference] + [color palette] + [detail level]`.  
A typical prompt looks like: “futuristic courier delivering glowing parcels, cyberpunk illustration, neon blue and magenta, high detail”. I keep the detail level at “high” to ensure the agent’s features remain distinct on fabric.

**Step 3 – Generate the image**  
I feed the prompt into Midjourney v5 via Discord. I run three variations, each with a different seed number (e.g., 11234, 56789, 98765) to explore composition options. I select the version where the agent’s pose is dynamic yet legible at small sizes.

**Step 4 – Refine in Photoshop**  
After download, I open the chosen PNG in Photoshop. I crop to a 4500 × 5400 pixel canvas (300 dpi) for print‑ready quality. I adjust contrast using the Levels tool, targeting a 1.2 – 1.4 mid‑tone range to preserve color vibrancy on cotton. I also add a 2 px stroke in a complementary shade to improve edge definition when the design is printed on dark garments.

**Step 5 – Export for production**  
I export the final file as a PNG with a transparent background and a separate CMYK PDF for the printer. I name the files using a consistent pattern: `agent_[role]_[color]_[date].png`, which helps the print shop locate the correct version quickly.

**Tool summary**  
- Canvas: 1080 × 1080 px, Canva Pro  
- Prompt generator: custom template, Midjourney v5  
- Editing: Photoshop CC, Levels adjustment, stroke addition  
- Export: PNG (transparent), CMYK PDF, 300 dpi

**Limitation / trade‑off**  
The primary trade‑off is rendering time versus detail. Pushing the “high detail” parameter often extends the generation process to 30 minutes or more per variation, which can slow down batch production for multiple tee designs. I mitigate this by pre‑selecting a moderate detail level for routine items and reserving the high‑detail setting for special‑edition prints.
