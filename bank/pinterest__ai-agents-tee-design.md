# AI agents tee design

# AI Agents Tee Design

I create tee designs for an automated online‑earning platform by orchestrating AI agents that generate, refine, and export graphics. Below is the workflow I follow, the tools I use, and the concrete numbers that keep the process reliable.

## 1. Define the brief
- **Target audience**: niche hobbyists, gamers, or pet lovers (chosen by the client’s product line).  
- **Key elements**: a central illustration, a short tagline, and a color palette limited to three shades.  
- **Deliverable specs**: 1080 × 1080 px canvas, 300 DPI, PNG with transparent background.

## 2. Prompt engineering with an AI image generator
I use **Stable Diffusion XL** via the **Automatic1111** web UI. The prompt template I keep in a text file looks like this:

```
A high‑detail illustration of {subject} wearing a {style} tee, {color palette}, clean lines, flat shading, 4k resolution, centered composition, no background
```

I replace the placeholders with specifics, for example:

- Subject: “a vintage motorcycle”
- Style: “retro badge”
- Color palette: “forest green, charcoal, cream”

I run the generator with **CFG scale 7**, **sampling steps 30**, and **seed 12345** to keep results reproducible. Typically I generate **4 variations** per prompt.

## 3. Selection and refinement
From the four outputs I pick the one with the strongest visual balance. I then open the chosen image in **Adobe Photoshop**:

- Crop to a **1:1 square** if needed, keeping the focal point at the center.  
- Adjust **levels** and **curves** to achieve the exact three‑color palette (I lock the color mode to **RGB/8**).  
- Add the tagline using **Montserrat Bold**, 48 pt, tracking set to **10**. The text is placed on the lower third, leaving a 5 % margin from the edge.

## 4. Export and quality check
After the design is finalized, I export two files:

1. **PNG** – 1080 × 1080 px, 300 DPI, transparent background.  
2. **JPG** – 1080 × 1080 px, 85 % quality, for quick previews.

I verify that the PNG file passes the platform’s automated checksum test (the system flags any file larger than 2 MB or with non‑standard color profiles).

## 5. Automation pipeline
The entire sequence is wrapped in a **Python 3.11** script that:

- Calls the Stable Diffusion API with the prepared prompt.  
- Downloads the top‑ranked image (based on a simple brightness metric).  
- Opens the image in Photoshop via its **COM** interface to apply the preset actions (color swap, text addition).  
- Saves the final PNG and JPG to the designated folder, then logs the **file size** and **creation timestamp** (the timestamp is only for internal tracking, not part of the published content).

The script runs on a **Windows 10** workstation with an **NVIDIA RTX 3080** GPU, processing a batch of **10 designs** in roughly **15 minutes**.

## 6. Honest limitation / trade‑off
The main trade‑off is **brand consistency**. While the AI can produce striking visuals quickly, it sometimes interprets the color palette loosely, resulting in hues that drift outside the client’s approved shades. I mitigate this by adding a post‑generation step where I manually adjust the hue/saturation curves, which adds about **2–3 minutes** per design but ensures the final tee aligns perfectly with brand guidelines.
