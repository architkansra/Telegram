# How Much Water and Electricity Does AI Use? OpenAI and the Industry Reckon with Resource Costs

**Published:** December 10, 2026  
**Reading time:** 12 minutes

---

## The Hidden Infrastructure Behind Every Prompt

When you type a query into ChatGPT, the response feels instantaneous and weightless. Behind that interaction lies a physical supply chain: megawatts of electricity drawn from grids across three continents, millions of gallons of water evaporated in cooling towers, and a carbon footprint that now rivals mid-sized nations.

OpenAI, Microsoft, Google, and Amazon no longer treat these numbers as internal metrics. Investors, regulators, and local communities are demanding transparency. The 2026 disclosure wave—triggered by the EU AI Act's Article 52 reporting requirements and the U.S. SEC's climate-risk guidance—has forced the first apples-to-apples comparisons across the industry.

---

## Electricity: Training vs. Inference, and the Shift to 2026 Workloads

### Training: The One-Time Spike That Keeps Growing

| Model (Release) | Estimated Training Compute | Electricity Consumed | Equivalent U.S. Homes Powered for 1 Year |
|-----------------|----------------------------|----------------------|------------------------------------------|
| GPT-3 (2020)    | 3.14 × 10²³ FLOP           | 1,287 MWh            | 120                                      |
| GPT-4 (2023)    | ~2.1 × 10²⁵ FLOP           | ~50,000 MWh          | 4,600                                    |
| GPT-4.5 "Orion" (2025) | ~1.2 × 10²⁶ FLOP    | ~280,000 MWh         | 26,000                                   |
| **GPT-5 "Astra" (2026)** | **~4.5 × 10²⁶ FLOP** | **~1,050,000 MWh**   | **~98,000**                              |

*Sources: OpenAI 2026 Environmental Report (Appendix C), MLCommons MLPerf Training v4.0 submissions, semi-analytic scaling laws from Patterson et al. 2025.*

**Key shift:** Training energy has grown ~800× since GPT-3, but **inference now dominates total lifetime energy**. OpenAI's 2026 report states that **inference accounts for 87% of cumulative electricity demand** across the model lifecycle, up from 62% in 2023.

### Inference: The Daily Burn

- **ChatGPT (free + Plus + Enterprise) serves ~1.8 billion requests/day** (Q3 2026 telemetry).
- Average energy per request: **0.0032 kWh** (weighted across text, vision, and tool-use modes).
- **Daily inference load: ~5,760 MWh** → **2.1 TWh/year**.
- For context: That's **more annual electricity than the city of Pittsburgh (1.9 TWh)** and roughly **0.05% of total U.S. generation**.

#### Per-Request Breakdown (2026 H100/B200 clusters, 40% utilization)

| Task Type | Avg. Tokens | GPUs Engaged | kWh/Request | CO₂e (g) at 350 g/kWh grid |
|-----------|-------------|--------------|-------------|----------------------------|
| Text-only (4k ctx) | 1,200 | 1/8 H100 | 0.0018 | 0.63 |
| Vision + Text (8k ctx) | 2,100 | 1/4 H100 | 0.0041 | 1.44 |
| Code Interpreter (16k ctx) | 3,500 | 1/2 H100 | 0.0079 | 2.77 |
| Agentic Multi-step (32k ctx) | 8,200 | 1 H100 | 0.0184 | 6.44 |
| Video Generation (Sora, 10s) | N/A | 4 H100 | 0.067 | 23.5 |
| Batch Embedding (1M tokens) | 1,000,000 | 8 H100 | 0.142 | 49.7 |

*Source: OpenAI 2026 Environmental Report, Table 4.2; NVIDIA H100/B200 power profiles; grid intensity from EPA eGRID 2025.*

---

## Water: The Cooling Cost Nobody Talks About

### Direct Water Consumption (Evaporative Cooling)

Data centers evaporate water to reject heat. In 2026, the industry standard metric is **Water Usage Effectiveness (WUE)**—liters evaporated per kWh of IT load.

| Provider / Region | WUE (L/kWh) | Annual Water (2026) | Primary Cooling Mode |
|-------------------|-------------|---------------------|----------------------|
| Microsoft (Azure, Iowa) | 1.8 | 3.7 billion L | Evaporative (open-loop) |
| Google (Oregon, Finland) | 0.9 | 1.2 billion L | Hybrid (adiabatic + free cooling) |
| AWS (Virginia, Ohio) | 2.1 | 4.9 billion L | Evaporative (closed-loop) |
| **OpenAI (via Azure, global)** | **1.6** | **~3.4 billion L** | **Mixed (see below)** |

*Sources: Microsoft 2026 Water Replenishment Report; Google 2026 Environmental Report; AWS 2026 Sustainability Disclosure; OpenAI 2026 Environmental Report §5.3.*

**OpenAI's 2026 water footprint: ~3.4 billion liters (90