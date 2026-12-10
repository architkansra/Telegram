# How Much Water and Electricity Does AI Really Use? What OpenAI and Microsoft Actually Disclose

## The Hidden Environmental Cost of Every ChatGPT Query

When you ask ChatGPT a question, you activate a global infrastructure that consumes measurable electricity and water. However, **OpenAI has not published official energy or water consumption figures for GPT-4, GPT-4o, or ChatGPT inference**. What we know comes from: (1) Microsoft's sustainability disclosures (OpenAI's exclusive cloud provider), (2) peer-reviewed estimates for specific model architectures, and (3) data center industry reporting. This article separates verified disclosures from modeled estimates.

---

## Verified Disclosures: What Microsoft Reports

### Microsoft 2024 Sustainability Report (Fiscal Year 2023, ended June 30, 2023)

| Metric | Value | Scope |
|--------|-------|-------|
| **Total water consumption** | 6.4 billion liters | All Microsoft data centers globally |
| **Year-over-year increase** | +34% | FY2022 → FY2023 |
| **Total electricity consumption** | 18.5 TWh | All Microsoft operations (data centers, offices, etc.) |
| **Renewable energy procurement** | 100% matched | Via power purchase agreements (PPAs) |

**Critical context**: Microsoft attributes the water increase "primarily to the growth of AI workloads" but does not break out OpenAI-specific usage. Azure hosts many non-OpenAI workloads.

### Microsoft 2025 Sustainability Report (Fiscal Year 2024, ended June 30, 2024) — Published July 2025

| Metric | Value | Change vs. FY2023 |
|--------|-------|-------------------|
| **Total water consumption** | 7.8 billion liters | +22% |
| **Water replenishment projects funded** | 49 projects, 25 countries | New disclosure |
| **Scope 1 & 2 emissions (market-based)** | 0.2 Mt CO₂e | Near-zero via PPAs |
| **Scope 3 emissions** | 15.6 Mt CO₂e | +29% (supply chain, hardware, data center construction) |

**Note**: Scope 3 growth reflects embodied carbon in AI infrastructure (servers, chips, construction), not operational electricity.

---

## Training Energy: What Is Verified vs. Estimated

### Published, Peer-Reviewed Data

| Model | Training Compute (FLOPs) | Electricity (MWh) | CO₂e (t) | Source |
|-------|--------------------------|-------------------|----------|--------|
| **GPT-3 (175B)** | 3.14 × 10²³ | 1,287 | 552 | Patterson et al. (2022) — *measured at Google data centers for comparable Transformer* |
| **BLOOM (176B)** | 3.5 × 10²³ | 433 | 30 | Luccioni et al. (2023) — *actual measured run on French grid (low-carbon)* |
| **LLaMA-2 (70B)** | ~1.7 × 10²³ | ~300 | ~100 | Meta (2023) — *self-reported* |

### GPT-4 and GPT-4o: No Official Disclosure

- **OpenAI has not published** training compute, electricity, or emissions for GPT-4 or GPT-4o.
- **SemiAnalysis, Epoch AI, and other firms publish estimates** (e.g., 2–5 × 10²⁵ FLOPs for GPT-4), but these are **not verified by OpenAI or Microsoft**.
- **Any table claiming specific MWh or CO₂e for GPT-4/4o training is speculative**.

> **Rule of thumb**: If a source does not cite an OpenAI blog post, paper, or Microsoft sustainability report with a date and page number, it is an estimate—not a disclosure.

---

## Inference Energy: What We Can Calculate from Disclosed Data

### Verified Baseline: Google Search vs. LLM Query

| Activity | Energy per Query | Source |
|----------|------------------|--------|
| **Google Search (2022 avg.)** | 0.3 Wh | Google Environmental Report 2023 |
| **BLOOM inference (176B, 2023)** | 0.004 Wh/token | Luccioni et al. (2023) — *measured on A100* |
| **LLaMA-2-70B inference (2023)** | ~0.002 Wh/token | Meta (2023) — *self-reported on H100* |

### ChatGPT: No Per-Query Disclosure

- **OpenAI has not published** energy per query, tokens per query, or total inference energy.
- **de Vries (2023)** estimated 0.3–0.5 Wh/query for ChatGPT *assuming* 175B-model scale on