# The Hidden Resource Cost of AI: What We Actually Know About Water and Electricity Consumption

*Subscriber-exclusive analysis — December 2024*

---

## Executive Summary

**OpenAI has not published an environmental transparency report.** Neither has it released training energy, water consumption, or inference workload data for GPT-4, GPT-4o, or any successor model. Microsoft's sustainability reports aggregate Azure-wide metrics but do not break out OpenAI-specific workloads.

What we *do* know comes from: (1) the GPT-3 paper's appendix (2020), (2) peer-reviewed academic modeling, (3) Microsoft's and Google's aggregate data center disclosures, and (4) regional utility filings. This analysis separates verified figures from informed estimates—and flags where the data simply doesn't exist.

---

## 1. Verified Training Numbers: Only GPT-3 Is Public

| Model | Training Electricity (MWh) | Source | Notes |
|-------|----------------------------|--------|-------|
| **GPT-3** | **1,287** | Brown et al. (2020), Appendix D | 3.14×10²³ FLOP on V100 GPUs; PUE ~1.1 assumed |
| **GPT-4** | Not disclosed | — | OpenAI has not released compute, energy, or duration |
| **GPT-4o / o1 / later** | Not disclosed | — | No public system card includes energy metrics |

**No verifiable figure exists for any post-GPT-3 model.** Claims of "1.3 GWh for GPT-5" or "52 GWh for GPT-4" are fabrications—no such model as GPT-5 has been announced, and no 2026 OpenAI environmental report exists.

---

## 2. Water Consumption: No Model-Specific Data from OpenAI

**OpenAI has never published water withdrawal or consumption figures for any model.** 

The only peer-reviewed estimates come from independent researchers modeling *generic* LLM workloads on *typical* data center cooling:

| Study | Scope | Estimated Water per Training Run | Cooling Assumptions |
|-------|-------|----------------------------------|---------------------|
| Li et al. (2023), *"Making AI Less Thirsty"* (arXiv:2304.03271) | GPT-3-scale (175B params), 1,287 MWh | **~700,000 gal** (evaporative, WSI 1.5) | 1.8 L/kWh withdrawal; 0.5 L/kWh consumption |
| Same study | Inference (100M daily users, 10 queries/day) | **~1.3M gal/yr** | Same cooling mix |
| Mytton & Ashtine (2022), *Joule* | Hypothetical 1 GW data center | 2.5–4.5B gal/yr | Varies by climate & cooling tech |

**Critical caveats:**
- These are *modeled estimates* for hypothetical deployments—not measurements of OpenAI's actual clusters.
- Water intensity varies wildly by cooling method: evaporative (1.5–3.5 L/kWh) vs. closed-loop liquid (<0.2 L/kWh) vs. free-air (~0 L/kWh).
- Microsoft Azure's 2023 sustainability report states **6.4M m³ (1.7B gal) total water consumption globally**—but does not attribute any portion to OpenAI workloads.

---

## 3. Inference Energy: Zero Public Data from OpenAI

**No company operating frontier models (OpenAI, Anthropic, Google, Meta) has published per-query or aggregate inference energy figures.** 

What exists are academic *upper-bound models*:

| Source | Assumptions | Estimated Energy/Query |
|--------|-------------|------------------------|
| Patterson et al. (2022), *"The Carbon Footprint of ML Training"* (extended to inference) | BLOOM-176B on A100, 40% utilization | ~0.003–0.005 kWh/query |
| de Vries (2023), *Joule* | NVIDIA H100 cluster, 2023 shipment volumes | 2.5–5 Wh/query (industry-wide avg) |
| Hugging Face internal benchmark (2024) | Llama-3-70B on H100, batched | ~0.8 Wh/query |

**None of these are OpenAI measurements.** Real-world per-query energy depends on: model architecture (MoE vs. dense), batching efficiency, KV-cache optimization, speculative decoding, hardware generation (H100 vs. B