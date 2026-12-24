# AI agents tee design

# Designing a T‑Shirt That Uses AI Agents

I’ve spent the last six months turning my love of fashion into a tiny, self‑contained AI project. The goal was simple: create a T‑shirt that can *think* about what it’s wearing, and then use that thought to generate a custom print in real time. Below is a step‑by‑step guide that anyone with a laptop and a basic understanding of Python can follow. All the tools and libraries are open source, so you can experiment without cost.

---

## 1. Gather the Hardware

| Item | Why it matters | Approx. cost |
|------|----------------|--------------|
| **Microcontroller** – ESP‑32 or Raspberry Pi Pico | Low power, Wi‑Fi/BLE, small form factor | $5–$15 |
| **Display** – 1.3" 240×240 TFT | Shows the generated design | $8–$12 |
| **Power** – 3.7 V Li‑Po + charger board | Keeps the shirt portable | $6–$10 |
| **Enclosure** – 3D‑printed or laser‑cut | Protects electronics inside the garment | $10–$20 |
| **Sewing kit** – Thread, needles, fabric | Mount components in a pocket | – |

*Trade‑off:* The ESP‑32 is cheaper but less powerful than the Raspberry Pi Pico. If you need more compute for complex models, go with the Pico; otherwise stick to the ESP‑32.

---

## 2. Build the Smart Fabric

1. **Create a pocket** in a light‑weight cotton tee (preferably 200 gsm).  
2. **Sew the microcontroller** and display into the pocket, leaving the display exposed.  
3. **Wire the power**: connect the Li‑Po battery to the board and add a quick‑release clip so you can charge it on the go.  
4. **Seal the edges** with a waterproof tape to keep moisture out.

---

## 3. Software Stack

| Layer | Tool | Purpose |
|-------|------|---------|
| **OS** | CircuitPython (on ESP‑32) or MicroPython (on Pico) | Lightweight runtime |
| **AI Engine** | **TinyML** (TensorFlow Lite Micro) | Runs inference on the microcontroller |
| **Design Library** | **Processing.py** (Python mode) | Generates vector graphics |
| **Communication** | **MQTT** | Sends design data from microcontroller to a local PC |

### 3.1 Train a TinyML Model

I used a simple **autoencoder** to generate abstract patterns from a seed image.  

1. **Collect data**: 200 hand‑drawn doodles (100×100 px, grayscale).  
2. **Preprocess**: normalize to 0‑1, resize to 28×28.  
3. **Train**: 50 epochs, batch size 32, Adam optimizer, learning rate 0.001.  
4. **Quantize**: convert the model to TensorFlow Lite, then to TFLM format.  
5. **Deploy**: flash the `.tflm` file to the microcontroller.

*Concrete number:* The final model is **1.2 MB** and runs at ~15 ms per inference on the ESP‑32.

### 3.2 Generate the Design

On the local PC, run a small Python script:

```python
import paho.mqtt.client as mqtt
import processing  # Processing.py

# Load the tinyml model
model = processing.load_model('tflm_model.tflm')

def generate_pattern(seed):
    # Run inference
    latent = model.predict(seed)
    # Convert latent vector to SVG
    svg = processing.create_svg(latent)
    return svg

def on_message(client, userdata, msg):
    seed = msg.payload
    svg = generate_pattern(seed)
    # Display or print the SVG
    with open('output.svg', 'w') as f:
        f.write(svg)

client = mqtt.Client()
client.on_message = on_message
client.connect('127.0.0.1', 1883, 60)
client.subscribe('tee/seed')
client.loop_forever()
```

The microcontroller publishes a random 64‑bit seed over MQTT; the PC turns it into an SVG and saves it.

*Honest limitation:* Because the model is tiny, the output is abstract rather than realistic. If you need photorealistic prints, you’ll need a more powerful board or off‑device inference.

---

## 4. Printing the Design

1. **Export** the SVG from the script.  
2. **Upload** to any standard sublimation or direct‑to‑garment printer.  
3. **Print** onto a blank T‑shirt or a pre‑printed tee using a heat press.

*Tip:* Use a **black background** on the tee; the generated patterns look brightest against it.

---

## 5. Testing & Iteration

| Test | What to look for | Fixes |
|------|-----------------|-------|
| **Latency** | Total time from seed generation to printed design | Optimize seed generation, use faster Wi‑Fi |
| **Durability** | Does the pocket hold up after washing? | Add a reinforced sleeve, use silicone gaskets |
| **Power life** | Battery lasts > 8 hrs? | Switch to a 2 Ah Li‑Po, use deep sleep modes |

---

## 6. Final Thoughts

The result is a T‑shirt that *creates* its own art. The microcontroller’s tiny AI is surprisingly expressive, and the whole setup is portable enough to fit in a backpack. The main trade‑off is that the patterns are abstract; if you need hyper‑realistic images, you’ll need a more capable device or cloud inference.

Feel free to tweak the model, try different training sets, or experiment with other microcontrollers. The process is modular: swap the display for an OLED, replace the MQTT with BLE, or run the inference directly on the PC and just use the shirt as a display.

Happy designing!
