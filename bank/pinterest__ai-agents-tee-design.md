# AI agents tee design

# Crafting AI Agent T‑Shirt Designs with Automated Workflows

I begin by defining a clear visual concept for the tee. The theme is a stylized AI agent represented as a sleek robot with flowing data streams. I write a concise brief that specifies:

- A central robot silhouette in a minimalist line‑art style  
- Two accent colors: electric blue and charcoal gray  
- A background pattern of abstract circuitry lines  
- A tagline placed beneath the robot reading “Code in Motion”

Next, I select the AI image generator I trust most: **Stable Diffusion** running locally with the **Automatic1111** web UI. I configure the settings for high‑quality output:

- Sampler: Euler a  
- Steps: 50  
- CFG scale: 7  
- Resolution: 1024 × 1024 pixels  

I then craft a prompt that encodes the brief with precise details:

```
"minimalist line art of a futuristic AI robot, sleek silhouette, electric blue highlights, charcoal gray shading, abstract circuitry background, clean vector style, high contrast, suitable for screen printing"
```

I generate **six variations** in a single batch, each differing slightly in line thickness and color balance. I review the results on my monitor and select the two strongest candidates.

After the AI step, I move to **Adobe Photoshop** for manual refinement:

1. I import the chosen PNG at 300 dpi and resize the canvas to **12 × 12 inches** (the standard printable area for most tee manufacturers).  
2. I convert the file to **CMYK** color mode to ensure accurate print colors.  
3. I isolate the robot silhouette on its own layer, adjust the line weight to 2 pt for crispness, and apply a subtle drop shadow to add depth without compromising printability.  
4. I test the tagline’s legibility by placing it in a bold sans‑serif font, size 36 pt, and check contrast against the background.

The final artwork meets the print shop’s specifications: 300 dpi, CMYK, 12 × 12 inches, and a maximum of three spot colors. I export the file as a **high‑resolution PDF** and upload it to a print‑on‑demand platform.

**Concrete workflow numbers**  
- Prompt creation: 5 minutes  
- AI generation (6 images): 12 minutes total  
- Photoshop refinement: 20 minutes  
- File export and upload: 3 minutes  

**Honest limitation**  
The trade‑off is that AI‑generated artwork often requires manual cleanup to meet the exact color‑profile and line‑quality standards required for screen printing. Skipping this step can result in unexpected color shifts or blurry edges on the finished tee, so I always allocate extra time for post‑generation editing.
