# How Much Water and Electricity Does AI Use?
*A Comprehensive Engineering and Environmental Assessment of Frontier AI Infrastructure*

---

## Executive Summary

Artificial intelligence has entered a phase of exponential infrastructure scaling. As frontier models expand from tens of billions to trillions of parameters, their physical resource requirements—specifically **electrical power** and **freshwater cooling**—have become critical constraints on grid capacity and municipal water systems.

Evaluating the environmental footprint of AI requires distinguishing between two distinct phases of computation and two distinct mechanisms of water usage:

1. **Lifecycle Computation Phases:**
   * **Training (Upfront Capital Energy):** Highly concentrated, hyper-intensive computation conducted over weeks or months on tens of thousands of synchronized accelerators.
   * **Inference (Operational Lifecycle Energy):** Distributed, continuous computation driven by hundreds of millions of user queries. While each query consumes negligible power in isolation, aggregate inference accounts for **70% to 90%** of an enterprise model's lifetime energy consumption within 12 to 18 months of deployment.
2. **Water Consumption Vectors:**
   * **On-Site (Direct) Consumption:** Evaporative cooling towers deployed at data centers to dissipate heat rejected by server racks.
   * **Off-Site (Indirect / Scope 2) Consumption:** Freshwater consumed by thermoelectric power plants (nuclear, natural gas, coal) to generate the electricity supplied to the data center.

| Metric | Single Search Query (Google) | Standard LLM Query (e.g., GPT-4o / Claude 3.5 Sonnet) | Frontier Model Training Run (e.g., GPT-4 class) |
| :--- | :--- | :--- | :--- |
| **Electricity** | ~0.0003 kWh (0.3 Wh) | ~0.001 – 0.003 kWh (1 – 3 Wh) | 50,000 – 65,000 MWh (50–65 GWh) |
| **Direct Water (On-Site)** | ~0.01 – 0.05 mL | ~5 – 15 mL | ~1.5 – 3.0 Million Liters |
| **Combined Water (Scope 1 + 2)**| ~0.1 – 0.5 mL | ~30 – 50 mL (~1 standard shot glass) | ~15 – 25 Million Liters |

---

## 1. Electrical Consumption: Training vs. Inference

The aggregate electricity consumed by an AI system is governed by accelerator thermal design power (TDP), cluster interconnects, storage infrastructure, and the facility's **Power Usage Effectiveness (PUE)**:

$$\text{Total Energy (MWh)} = \frac{\text{IT Equipment Energy (MWh)} \times \text{PUE}}{1,000}$$

Where average hyperscale PUE ranges between **1.10 and 1.25** (with 1.0 being theoretical perfection).

### 1.1 Frontier Model Training Run Benchmarks

Model training requires thousands of interconnected GPUs operating at continuous high sustained utilization (often 40%–60% Model Flops Utilization or MFU) over 60 to 120 days.


+-----------------------------------------------------------------------------------+
| MODEL TRAINING ELECTRICITY CONSUMPTION (MWh)                                      |
+-----------------------------------------------------------------------------------+
| BLOOM (176B)         | 433 MWh                                                    |
| GPT-3 (175B)         | 1,287 MWh                                                  |
| Llama 2 (70B)        | 1,440 MWh                                                  |
| Llama 3 (405B)       | 39,300 MWh                                                 |
| GPT-4 (MoE ~1.8T est)| 55,000 - 65,000 MWh                                        |
+-----------------------------------------------------------------------------------+


* **BLOOM (176B parameters):** Consumed 433 MWh directly; accounting for data center PUE and hardware manufacturing, the total lifecycle was 1,066 MWh (*Luccioni et al., Hugging Face*).
* **GPT-3 (175B parameters):** Consumed approximately 1,287 MWh over its training runs on NVIDIA V100/A100 clusters (*Patterson et al., Google/UC Berkeley*).
* **Llama 3 (405B parameters):** Meta disclosed that training the 405B flagship model required roughly 16,000 NVIDIA H100 GPUs running continuously for months, totaling approximately 39.3 GWh (39,300 MWh) of electricity—equivalent to the annual electricity consumption of roughly 3,600 average American households.
* **GPT-4 (Multimodal MoE, ~1.8 Trillion parameters):** While OpenAI does not publicly disclose precise run logs, architectural reverse-engineering and third-party lifecycle analyses estimate compute costs between 50,000 and 65,000 MWh (driven by ~25,000 NVIDIA A100s across 90–100 days).

### 1.2 The Inference Inversion: Why Deployment Dominates

While a single query uses mere fractions of a watt-hour, frontier services operate at astronomical scale. 

* **Per-Token Cost:** A 1,000-token prompt-and-response cycle on a mixture-of-experts (MoE) model draws between **0.001 kWh and 0.003 kWh** (1 to 3 Wh). 
* **The Aggregate Scale:** Serving 300 million active users processing an average of 10 interactions per day (at 1.5 Wh per interaction) requires:

$$300{,}000{,}000 \times 10 \times 1.5\text{ Wh} = 4{,}500{,}000\text{ kWh/day} = 4.5\text{ GWh/day} \approx 1.64\text{ TWh/year}$$

At this volume, an inference deployment surpasses its entire initial training budget in **under two weeks**.

---

## 2. Water Consumption: Direct Evaporation vs. Grid Footprint

Data centers generate thermal density that traditional mechanical air chillers cannot always manage efficiently without excessive power. Consequently, operators balance electricity and water usage via **Water Usage Effectiveness (WUE)**:

$$\text{WUE} = \frac{\text{Annual Water Consumption (Liters)}}{\text{IT Equipment Energy (kWh)}}$$

Hyperscale data centers average a WUE of **0.2 to 1.8 Liters per kWh**, depending heavily on ambient climate and cooling technology.


                    ┌──────────────────────────────────────────┐
                    │    DATA CENTER COOLING EQUILIBRIUM       │
                    └──────────────────────────────────────────┘
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
     [HIGH AMBIENT TEMPERATURE]                     [WATER SCARCITY / HIGH COST]
     • Run evaporative cooling towers               • Run dry mechanical chillers (CRAC)
     • Saves Electricity (Low PUE ~1.1)             • Saves Water (Low WUE ~0.0 - 0.2)
     • High Direct Water Consumption                • Higher Electricity Usage (High PUE ~1.4)
     • High local aquifer depletion                 • Increased off-site power plant water draw


### 2.1 The Two Channels of AI Water Usage

1. **Direct (Scope 1) Water:** 
   Cooling towers circulate cold water across heat exchangers. To prevent mineral build-up, a portion of this water is continually evaporated into the atmosphere, while another portion (*blowdown water*) is discharged. For example, during the training of GPT-4 in West Des Moines, Iowa, Microsoft’s data center cluster withdrew tens of millions of gallons of municipal water during the peak summer cooling season.
2. **Indirect (Scope 2) Water:**
   Thermoelectric power generators (coal, natural gas, nuclear) rely on vast quantities of water to condense steam loops. In the United States, average thermoelectric generation consumes roughly **1.5 to 7.5 liters of water per kWh produced**, depending on whether cooling lakes, once-through systems, or cooling towers are used.

### 2.2 Water Footprint per Query and Task

Peer-reviewed assessments by researchers at UC Riverside and UT Arlington (*Li, Ren, et al.*) model total water intensity (Scope 1 + Scope 2) across regional deployment zones:

* **Short Conversation (20–50 prompts/responses):** Consumes approximately **500 mL** of freshwater (the equivalent of a standard plastic water bottle).
* **Code Generation / Deep Reasoning Tasks (Chain-of-Thought):** Because advanced models (e.g., OpenAI o1, o3, or Claude 3.5 Sonnet Extended Thinking) generate thousands of hidden tokens before returning an output, electrical draw and water consumption scale proportionally—consuming between **15 and 40 mL per complex response**.

---

## 3. Structural Analysis: OpenAI and the Hyperscalers

Proprietary frontier model builders rely on partner hyperscale cloud providers (OpenAI on Microsoft Azure; Anthropic on AWS and Google Cloud). Consequently, corporate sustainability reports provide the baseline for actual resource absorption.

### 3.1 Corporate Resource Draw Analysis (2020–2025 Trends)

| Provider | Global Electricity Consumption (Annual) | Global Water Consumption (Annual) | Notes on AI Infrastructure Impact |
| :--- | :--- | :--- | :--- |
| **Microsoft** | ~24,000 GWh | ~