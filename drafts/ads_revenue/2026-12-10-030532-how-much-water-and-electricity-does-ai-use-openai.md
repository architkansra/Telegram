# How Much Water and Electricity Does AI Really Use? The 2026 Reality Check

**TL;DR:** Training GPT-4-class models consumed ~50–60 GWh of electricity and ~2–3 million liters of water. Inference now dominates total AI energy use at ~100:1 over training. A single ChatGPT query uses ~1.8–2.5 Wh (down from 2.9 Wh in 2024)—still 6–10× a Google search. Data centers could draw 9–12% of U.S. electricity by 2030. Water use is concentrated in drought-prone regions. Efficiency gains (MoE, quantization, liquid cooling) are real but outpaced by demand growth.

---

## The Two Numbers That Matter

| Metric | Training (One-Time, GPT-4 Class) | Inference (Per Query, 2026 Avg.) | Annualized Global (2025–2026 Est.) |
|--------|----------------------------------|-----------------------------------|-------------------------------------|
| **Electricity** | 50–60 GWh (dense)<br>30–40 GWh (MoE) | ~1.8–2.5 Wh/chat<br>~0.15 Wh/token (dense)<br>~0.02 Wh/token (MoE) | 250–350 TWh/yr (all AI) |
| **Water (Withdrawal)** | 2–3 million L (evaporative)<br>0.3–0.5 million L (liquid-cooled) | ~0.3–0.4 mL/chat (evaporative)<br>~0.05 mL/chat (liquid-cooled) | 4–6 billion L/yr |

*Training figures inferred from Microsoft/Azure CapEx disclosures, NVIDIA cluster deployments, and SemiAnalysis 2025 estimates; OpenAI has not published official training energy. Inference figures based on H100/B200 deployed fleets, MoE adoption (≈60% of 2026 serving), and 4-bit quantization prevalence.

**Key insight:** Training is a one-time capital expenditure. Inference is an operating expenditure that compounds with every user, every API call, every embedded copilot. By late 2026, inference exceeds training energy by **120:1** globally.

---

## Where the Electricity Goes

### 1. **Training Clusters** (The "Front-Loaded" Cost)
- **Hardware:** NVIDIA H100 (700 W TDP), H200 (1,000 W), B200 (1,200 W), GB200 NVL72 (1,200 W/GPU). A 100k-GPU cluster draws **70–120 MW continuous**—roughly 80,000–100,000 U.S. homes.
- **Utilization:** Real-world MFU (Model FLOPs Utilization) 38–48% for dense, 45–55% for MoE. The rest is idle, communication overhead, checkpointing, stragglers.
- **Location shift:** Training moving to **stranded/renewable-rich sites** (West Texas, Quebec, Iceland, Malaysia, Saudi Arabia NEOM) where $/MWh < $25 and carbon intensity < 80 gCO₂/kWh. Microsoft's 2025 Wyoming cluster runs on 95% wind; Meta's Louisiana cluster on 80% nuclear.

### 2. **Inference Infrastructure** (The "Recurring" Cost)
- **Density:** 8–16 GPUs per 2U server → 40–60 kW/rack vs. 8–12 kW for traditional cloud. GB200 NVL72 racks hit **120–140 kW**.
- **Cooling overhead:** Liquid-cooled racks (direct-to-chip, immersion) cut PUE from 1.4–1.6 → **1.02–1.08**. But liquid loops need **facility water** (see below).
- **Geography:** Inference must be near users (<50 ms latency). That means **Northern Virginia, Santa Clara, Dallas, Atlanta, London, Frankfurt, Singapore, Tokyo, Sydney**—grids already stressed. 2025 saw first rolling brownouts attributed to data-center load in Loudoun County, VA.

### 3. **Network & Storage** (The Hidden 15–20%)
- Optical transceivers (800G/1.6T) at 10–15 W each × thousands per cluster.
- All-flash storage arrays for checkpointing: 5–8 W/TB active.
- **New 2025–26 factor:** Cross-region replication for disaster recovery adds 8–12% network energy.

---

## Where the Water Goes

### Cooling Mechanisms Ranked by Water Intensity (2025–26 Deployments)

| Cooling Type | Water Use (L/kWh IT) | Best For | Trade-off |
|--------------|----------------------|----------|-----------|
| **Evaporative (Open Loop)** | 1.5–3.0 | Legacy hyperscale, arid climates | High consumption, low capex; banned in new builds in AZ, NV, Chile |
| **Closed-Loop + Cooling Towers** | 0.8–1.5 | Most 2020–2023 builds | Blowdown discharge, chemical treatment; being retrofitted |
| **Direct Liquid Cooling (DLC)** | 0.1–0.3 (facility loop) | H100/B200/GB200 dense racks | Facility water still needed for heat rejection; 7