# AI agents tee design

# Designing a T‑Shirt with an AI Agent: A Step‑by‑Step Guide

When I first tried to make a custom tee for my tech‑blog community, I realized that the whole process could be automated. Instead of juggling sketches, mock‑ups, and color swatches, I built a lightweight AI agent that handles the creative workflow for me. Below is the exact recipe I use, with concrete tools, numbers, and a single honest trade‑off that you should keep in mind.

---

## 1. Set Up the AI Agent

| Tool | Why it matters | How to install |
|------|----------------|----------------|
| **Python 3.11+** | Stable, supports the latest libraries | `pyenv install 3.11.7` |
| **OpenAI API** | Text‑to‑image generation (DALL‑E 3) | `pip install openai` |
| **Pillow** | Image manipulation (resizing, overlay) | `pip install pillow` |
| **Requests** | API calls to print‑on‑demand services | `pip install requests` |

Create a `.env` file in your project root:

```dotenv
OPENAI_API_KEY=sk-XXXXXXXXXXXXXXXX
PRINTFUL_API_KEY=pf-XXXXXXXXXXXXXXXX
```

Load it in Python:

```python
import os
from dotenv import load_dotenv
load_dotenv()
```

---

## 2. Feed the Prompt

I keep a prompt template that balances detail and flexibility:

```text
Create a minimalist t‑shirt design for a tech community. The front should feature a stylized AI agent icon in blue (#0A84FF) and a bold, sans‑serif text: "Code & Coalesce". The background must be a soft gray (#F5F5F5). Size: 4500 × 5400 px (300 ppi) for high‑resolution printing. Avoid text overlays on the image itself.
```

**Tip:** Replace the color hex codes or text if you want a different brand look. Keep the dimensions consistent to match most print‑on‑demand providers.

---

## 3. Generate the Image

```python
import openai
from PIL import Image
import io

prompt = """<your prompt from step 2>"""

response = openai.Image.create(
    model="dall-e-3",
    prompt=prompt,
    size="4500x5400",
    quality="hd",
    n=1
)

image_bytes = base64.b64decode(response["data"][0]["b64_json"])
image = Image.open(io.BytesIO(image_bytes))
image.save("design.png")
```

The agent returns a PNG file named `design.png`. If the output isn’t exactly what you want, tweak the prompt or add a negative prompt like “no watermark”.

---

## 4. Polish with Pillow

Sometimes the AI puts a faint gray border or a tiny logo that clashes with the shirt’s color. Use Pillow to clean that up.

```python
from PIL import Image, ImageDraw

im = Image.open("design.png")
draw = ImageDraw.Draw(im)

# Remove a 10‑pixel border (if present)
border = 10
im = im.crop((border, border, im.width - border, im.height - border))

# Ensure background stays gray (#F5F5F5)
bg = Image.new("RGB", im.size, (245, 245, 245))
im = Image.composite(im, bg, im)

im.save("final_design.png")
```

---

## 5. Upload to Print‑On‑Demand

I use Printful because of its API simplicity and high‑quality shirts. Below is a minimal script to create a mock‑up.

```python
import requests

api_key = os.getenv("PRINTFUL_API_KEY")
headers = {"Authorization": f"Basic {api_key}"}

payload = {
    "variant_id": 123456,  # Replace with your product variant ID
    "quantity": 1,
    "image_url": "https://example.com/final_design.png",
    "side": "front",
    "color": "white"
}

response = requests.post(
    "https://api.printful.com/print-fulfillment/create",
    json=payload,
    headers=headers
)

print(response.json())
```

The API will return a mock‑up URL and an order ID once the shirt is printed.

---

## 6. Quality Check

- **Resolution:** 300 ppi at 4500 × 5400 px ensures crisp prints.
- **Color fidelity:** Use a calibrated monitor; the hex codes I use match Pantone 2725C.
- **File type:** PNG with a transparent background is safest for overlaying on different shirt colors.

---

## 7. Honest Trade‑off

**Speed vs. Precision.** The AI can produce a near‑ready design in seconds, but it may not always align perfectly with brand guidelines or print constraints. You’ll often need a quick round of manual fine‑tuning—especially if you have a strict color palette or need to avoid certain visual elements. The extra tweak is usually under 10 minutes, but it’s a reality you should factor into your workflow.

---

### Summary

1. **Set up** Python, OpenAI, Pillow, and Printful.
2. **Write a concise prompt** with dimensions, colors, and text.
3. **Generate** with DALL‑E 3, then polish with Pillow.
4. **Upload** to Printful via API.
5. **Validate** resolution and colors.
6. **Accept** the minor manual tweak as a normal part of the process.

With these steps, you can create a professional‑looking, AI‑generated t‑shirt design in under an hour, ready for any community, brand, or personal project. Happy designing!
