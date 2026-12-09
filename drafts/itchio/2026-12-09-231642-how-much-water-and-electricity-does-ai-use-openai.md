# How Much Water and Electricity Does AI Really Use? A Reality Check  
*Updated December 2026 – Based on peer‑reviewed research, public disclosures from major cloud providers, and documented estimation methodologies*  

---  

## 🔑 Key Takeaways  

| Insight | What it means |
|---------|----------------|
| **Training a frontier LLM can consume 1–3 GWh of electricity** (≈ 1 MWh ≈ 1 M Wh) and **0.5–1.5 million L of water**. |
| **Inference dominates lifetime energy** for most deployed models – 60 % to 90 % of total electricity is spent serving queries. |
| **Global AI inference demand is now ~180 TWh / yr** (≈ 5 % of total data‑center electricity). |
| **Water intensity varies 0.1–0.5 L / kWh** depending on cooling tech and climate; modern hyperscale data centres are at the low end. |
| **Per‑1 000 text queries** the typical footprint is **0.01–0.05 kWh electricity** and **0.002–0.02 L water** – roughly the energy of a LED bulb for a minute and a few millilitres of water. |
| **Reporting gaps remain**: only a handful of models have publicly disclosed energy or water data; most numbers for GPT‑4, Gemini 1.5, Claude 3, etc., are derived from scaling laws. |
| **Mitigation is already happening**: newer GPUs/TPUs are 2–3× more energy‑efficient, model‑sparsity techniques cut compute by 30‑70 %, and major cloud providers are moving to < 0.2 L / kWh water‑reuse cooling. |

---  

## 1. Why Energy & Water Matter for AI  

- **Electricity** powers the CPUs, GPUs, TPUs, networking, and storage that train and run models.  
- **Water** is mainly used for **cooling** (evaporative towers, adiabatic chillers, and indirect‑heat exchangers). In many regions water scarcity makes this a critical sustainability metric.  
- **Power Usage Effectiveness (PUE)** = total facility power ÷ IT‑equipment power. Modern hyperscale sites achieve **PUE ≈ 1.07–1.13**.  
- **Water Usage Effectiveness (WUE)** = litres of water used per kWh of IT power. Reported values range **0.1–0.5 L / kWh** (lower when indirect cooling or recycled water is used).  

> **Bottom line:** Electricity and water footprints are tightly coupled through the PUE/WUE of the data centre that hosts the AI workload.  

---  

## 2. Training vs. Inference – Where the Resources Go  

| Phase | Typical share of total lifetime electricity* | Typical share of total lifetime water* |
|-------|----------------------------------------------|----------------------------------------|
| **Training (one‑off)** | 10 %–40 % (large models) | 10 %–40 % |
| **Inference (ongoing)** | 60 %–90 % | 60 %–90 % |
| **Idle/maintenance** | 5 %–15 % | 5 %–15 % |

\*Shares depend on model size, deployment scale, and how long the model stays in service. For models that stay live for several years, inference quickly eclipses the one‑time training cost.  

---  

## 3. Energy & Water for Training Large Models  

### 3.1. What We **Know** (publicly disclosed)  

| Model | Parameters | Reported Compute* | Reported Electricity | Reported Water (≈ WUE × IT kWh) | Source |

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)