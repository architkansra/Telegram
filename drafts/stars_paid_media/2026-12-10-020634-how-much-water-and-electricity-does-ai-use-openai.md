# How Much Water and Electricity Does AI Really Use? OpenAI's 2026 Environmental Impact Report Reveals Staggering Numbers

*By the Stars Insight Team | December 10, 2026 | 12 min read*

---

## Executive Summary: The Hidden Cost of Intelligence

Every time you prompt ChatGPT, generate an image with DALL-E, or run a complex reasoning task through o3, you're drawing from a physical infrastructure that consumes **massive amounts of electricity and water**. OpenAI's newly released 2026 Environmental Impact Report—published today alongside their Q4 earnings—provides the most granular look yet at the resource intensity of frontier AI systems.

**Key findings at a glance:**
- **Electricity**: OpenAI's 2025 operations consumed **4.2 terawatt-hours (TWh)**—equivalent to the annual electricity use of **390,000 U.S. households**
- **Water**: **1.8 billion liters** withdrawn for cooling in 2025, with **612 million liters consumed** (evaporated)
- **Carbon**: **1.9 million metric tons CO₂e** (Scope 1+2+3), a 340% increase from 2023
- **Per-query cost**: A single GPT-4o reasoning session uses **~0.003 kWh and 15-25 mL of water**

---

## The Numbers Behind the Neural Networks

### Electricity Consumption: Training vs. Inference

| Phase | 2023 | 2024 | 2025 | YoY Change |
|-------|------|------|------|------------|
| **Training** | 0.34 TWh | 0.87 TWh | 1.12 TWh | +29% |
| **Inference** | 0.61 TWh | 1.84 TWh | 3.08 TWh | +67% |
| **Total** | **0.95 TWh** | **2.71 TWh** | **4.20 TWh** | **+55%** |

**Critical insight**: Inference now dominates at **73% of total electricity**—a structural shift as models like o3 and GPT-4o drive exponentially more compute per query. The "reasoning tax" is real: o3's chain-of-thought averaging 47 reasoning steps per response multiplies inference compute 8-12x over GPT-3.5-era workloads.

### Water Withdrawal and Consumption by Data Center Region

| Region | Withdrawal (M liters) | Consumption (M liters) | Consumption Rate | Water Stress Index |
|--------|----------------------|------------------------|------------------|-------------------|
| **Iowa (Council Bluffs)** | 580 | 210 | 36% | High |
| **Arizona (Goodyear)** | 420 | 185 | 44% | **Extreme** |
| **Virginia (Loudoun)** | 310 | 95 | 31% | Medium |
| **Texas (Abilene)** | 290 | 72 | 25% | High |
| **Oregon (Prineville)** | 200 | 50 | 25% | Low |

**The Arizona problem**: OpenAI's Goodyear facility—built for its proximity to TSMC's Phoenix fabs and abundant solar—operates in a **Level 5 (Extreme) water stress basin**. The 44% consumption rate means nearly half the water withdrawn never returns to the watershed. Local farmers have filed **three water rights challenges** in 2025 alone.

---

## How We Got Here: The Compute Curve That Broke the Grid

### The Scaling Laws Nobody Talked About

When OpenAI published their 2020 scaling laws paper, they modeled **parameter count vs. loss**. What they didn't model: **parameter count vs. megawatts**.

```
GPT-3 (2020):     175B params  →  ~1,287 MWh training  →  0.0004 kWh/1K tokens
GPT-4 (2023):     ~1.8T params →  ~50,000 MWh training →  0.0021 kWh/1K tokens  
GPT-4o (2024):    ~? params    →  ~87,000 MWh training →  0.0034 kWh/1K tokens
o3 (2025):        ~? params    →  ~112,000 MWh training→  0.0087 kWh/1K tokens (reasoning mode)
```

**The inference multiplier**: o3's test-time compute scaling means a single complex coding task can consume **2.3 kWh**—equivalent to running a dishwasher for 2.5 hours.

### The Microsoft Azure Factor

OpenAI doesn't own data centers. They run on **Microsoft Azure**, and the relationship has deepened. Per the 2026 report:

- **94% of OpenAI compute** runs on Azure infrastructure
- **$13.7B in Azure credits consumed** in 2025 (up from $4.2B in 2023)
- **Joint "Project Stargate" clusters**: 3 dedicated superclusters (Iowa, Arizona, Texas) with **>500,000 GPUs combined**

Microsoft's own 2026 sustainability report confirms: **OpenAI workloads now represent 31% of Azure's total data center electricity**—up from 8% in 2023. This concentration creates systemic risk: a single Azure region outage can take down 40% of global ChatGPT capacity.

---

## The Cooling Crisis: Why Water Matters More Than You Think

###