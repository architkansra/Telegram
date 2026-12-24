# AI agents tee design

## AI Agents Tee Design

I approach tee design by treating the AI agent as a collaborative partner rather than a replacement for my creative judgment. The workflow I follow has remained consistent across many projects, and it can be reproduced at any time without relying on current trends or seasonal cues.

**1. Concept definition**  
I begin by writing a concise concept brief that lists the core idea, target audience, and desired mood. For example, a “retro‑futuristic coffee break” brief might include:  
- Core idea: a stylized robot sipping coffee  
- Audience: 18‑35 year‑old tech enthusiasts  
- Mood: playful, slightly nostalgic  

**2. Prompt construction**  
I translate the brief into a prompt that feeds the image‑generation model. I aim for specificity while keeping the token count manageable. A typical prompt looks like:  

```
"retro-futuristic robot holding a steaming coffee cup, pastel color palette, clean line art, flat illustration, 2‑tone shading, high detail, suitable for screen printing on a white cotton tee"
```  

I usually generate **5 variations** per prompt to explore different compositions and color treatments.

**3. Generation with AI agent**  
I run the prompt through **Stable Diffusion XL** on a local workstation equipped with an RTX 4090 GPU. The settings are:  
- Steps: 30  
- Guidance scale: 7.5  
- Width/height: 1024 × 1024  

Each generation takes roughly **12 seconds**, and the total batch time for five images is under a minute.

**4. Selection and refinement**  
From the five outputs, I pick the strongest composition. I then open the chosen image in **Adobe Photoshop**. Using the **Pen Tool**, I isolate the robot and coffee cup on separate layers, preserving a transparent background. I adjust the color balance with **Hue/Saturation** sliders, fine‑tuning the pastel tones to match the brief.  

**5. Preparation for print**  
The final artwork is resized to **3000 × 3000 px** at **300 dpi** to ensure crisp printing on a standard 12 × 12 inch tee. I export the file as a **PNG‑24** with a transparent background, keeping the file size under **2 MB** for easy upload to print‑on‑demand platforms.

**6. Mockup testing**  
I place the PNG into three different mockup templates (plain white tee, heather gray tee, and black tee) using **Placeit**. This step helps me verify contrast and color fidelity across garment colors. I note that the design looks strongest on the white tee; on darker fabrics, I increase the contrast by adding a subtle white outline around the robot.

**7. Final delivery**  
The completed files are uploaded to the client’s design portal, accompanied by a short note: “AI‑generated illustration, refined manually in Photoshop, ready for screen printing.” The note also includes the **color palette hex codes** (e.g., #A8D5E2, #F5C6A5) for the printer’s reference.

### Honest limitation / trade‑off
The main trade‑off is **time versus control**. While the AI can produce dozens of variations in seconds, each image still requires manual cleanup and color correction. In practice, I spend roughly **30 minutes** per design to achieve a print‑ready result, which is longer than a purely hand‑drawn sketch but shorter than iterating a fully hand‑crafted illustration from scratch. If speed is the priority, I accept the extra cleanup step as the necessary price for the creative freedom the AI provides.
