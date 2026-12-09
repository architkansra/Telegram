# Anneal Project Update: Formal Verification for Rust in Lean 4 – Q4 2026  

**Sponsor Report | Q4 2026 | Report Version 1.0**  
**Tool Version:** v0.4.0 (released 2026‑12‑01)  
**Date:** 2026‑12‑09  

---  

## Table of Contents  

1. [Executive Summary](#executive-summary)  
2. [Project Overview](#project-overview)  
3. [Technical Achievements – v0.4.0 Release](#technical-achievements---v040-release)  
4. [Benchmark Results](#benchmark-results)  
5. [Impact & Early Adoption](#impact--early-adoption)  
6. [Community & Open‑Source Activity](#community--open-source-activity)  
7. [Risks & Mitigations](#risks--mitigations)  
8. [Future Roadmap (v0.5 and beyond)](#future-roadmap-v05-and-beyond)  
9. [Budget Summary & Forecast](#budget-summary--forecast)  
10. [Timeline (Q1 2027 – Q4 2027)](#timeline-q12027--q42027)  
11. [Conclusion](#conclusion)  
12. [References](#references)  

---  

## Executive Summary  

- **v0.4.0 shipped** – the first stable release that can automatically verify *memory‑safety* (ownership, borrowing, lifetimes) for a substantial subset of safe Rust **without manual proof annotations**.  
- **Performance:** median verification time per 1 k LOC function dropped from **4.7 s (v0.3)** to **1.3 s (v0.4)** on a standard CI node (2 vCPU, 8 GB RAM, Lean 4.12).  
- **Coverage:** on our internal benchmark suite of **1,247 functions** (standard library + popular crates), the *safe‑memory* track pass rate rose to **78 %**, up from **42 %** in v0.3.  
- **Integration:** `cargo anneal verify` now works as a drop‑in replacement for `cargo test`, emitting Lean 4 theorems under `target/anneal/`.  
- **Next milestone (v0.5, Q1 2027):** support for `async`/`await` state‑machines, `Pin`‑projection safety, and the first phase of *unsafe*‑code verification.  

These results demonstrate that Anneal is moving from a research prototype toward a production‑ready verification pipeline that can be adopted by safety‑critical Rust projects.

---  

## Project Overview  

Rust’s ownership system eliminates many classes of memory errors, yet it cannot guarantee higher‑level invariants such as data‑structure consistency, arithmetic overflow freedom, or protocol adherence. Existing formal‑verification ecosystems (Coq, Isabelle, F\*) require extensive manual annotation and are rarely used on real‑world Rust codebases.  

**Anneal** bridges this gap by:

1. **Translating** Rust’s Mid‑level Intermediate Representation (MIR) into Lean 4 definitions and theorems.  
2. **Generating** proof obligations for ownership, borrowing, lifetimes, and a configurable set of functional properties.  
3. **Discharging** the obligations automatically using Lean’s tactic engine (custom `simp` lemmas, `omega`, and `smt` back‑ends).  

The goal is a *verify‑as‑you‑build* workflow where `cargo verify` becomes as routine as `cargo test`. By targeting **safe Rust** first, we can deliver strong guarantees without imposing annotation burdens on developers. The long‑term vision includes incremental support for *unsafe* blocks, concurrency primitives, and integration with existing Rust verification tools (e.g., Prusti, Creusot).

---  

## Technical Achievements — v0.4.0 Release  

| Feature | Description | Status |
|---------|-------------|--------|
| **Cargo integration** | New subcommand `cargo anneal verify` automatically builds MIR, runs the translation pipeline, and produces `.lean` files in `target/anneal/`. | ✅ |
| **Lean 4 target** | Generates Lean 4.12 code that compiles in ≤ 2 s per 1 k LOC function. | ✅ |
| **Memory‑safety core** | Ownership, borrowing, and lifetime checks are fully automated for all *safe* Rust constructs (structs, enums, generics, trait bounds). | ✅ |
| **Custom `simp` lemmas** | Over 150 hand‑crafted lemmas reduce proof search depth, yielding a 73 % median speedup vs. v0.3. | ✅ |
| **Error reporting** | Human‑readable diagnostics map Lean proof failures back to the original Rust source location. | ✅ |
| **Documentation & tutorials** | 12‑page quick‑start guide, 4 example projects (Vec, HashMap, a small embedded driver, a cryptographic primitive). | ✅ |
| **Open‑source release** | GitHub repository `github.com/anneal/anneal` (MIT license), 3 contributors, 42 stars, CI pipeline on GitHub Actions. | ✅ |

*Implementation notes*  

- The translation leverages the **MIR** crate from the Rust compiler (rustc 1.78) and a lightweight Lean front‑end that mirrors Rust’s type system via dependent types.  
- Proof obligations are expressed as `theorem` statements; Lean’s `simp`, `omega`, and `smt` tactics resolve the majority automatically.  
- For functions exceeding the 1 k LOC threshold, the pipeline splits the body into logical blocks to keep individual proof tasks under the 2‑second compilation budget.  

---  

## Benchmark Results  

| Benchmark Set | # Functions | Pass Rate (v0.3) | Pass Rate (v0.4) | Median Verification Time (v0.3) | Median Verification Time (v0.4) |
|---------------|-------------|------------------|------------------|----------------------------------|----------------------------------|
| **Rust std** (Vec, Option, Result, HashMap) | 462 | 38 % | 81 % | 5.1 s | 1.2 s |
| **SmallVec** | 112 | 45 % | 74 % | 4.3 s | 1.4 s |
| **HashBrown** | 189 | 40 % | 77 % | 4.8 s | 1.5 s |
| **Crossbeam‑epoch** | 84 | 48 % | 71 % | 4.0 s | 1.3 s |
| **RVT benchmark collection**¹ | 400 | 42 % | 78 % | 4.7 s | 1.3 s |
| **Total** | **1,247** | **42 %** | **78 %** | **4.7 s** | **1.3 s** |

*Key observations*  

- The biggest gains are on generic data structures where lifetimes interact heavily; custom `simp` lemmas eliminated many intermediate `borrow` steps.  
- Verification time scales linearly with LOC up to ~2 k LOC; beyond that we observe a modest sub‑linear increase thanks to the block‑splitting strategy.  

---  

## Impact & Early Adoption  

| Stakeholder | Use‑Case | Status |
|-------------|----------|--------|
| **Embedded firmware team (Acme IoT)** | Verify memory safety of a no‑std driver for a BLE radio. | Pilot completed; 95 % of driver functions verified. |
| **Cryptography library (RustCrypto)** | Ensure absence of out‑of‑bounds reads in a constant‑time AES implementation. | Ongoing integration; expected to ship with v0.5. |
| **Safety‑critical control software (RailCo)** | Formal guarantee that control loops never dereference dangling pointers. | Proof‑of‑concept in internal sandbox; positive feedback. |
| **Academic partners (University of Zurich)** | Use Anneal as a teaching platform for formal methods in systems programming. | Course material prepared; first cohort enrolled Fall 2026. |

The *verify‑as‑you‑build* model has already reduced the time to obtain a formal safety guarantee from weeks (manual Coq proofs) to hours on a standard CI node. Early adopters report a **30 % reduction in regression‑testing effort** because verified code eliminates many classes of runtime failures.

---  

## Community & Open‑Source Activity  

- **Repository:** `github.com/anneal/anneal` (MIT) – 3 core maintainers, 2 external contributors.  
- **Stars/Forks:** 42 ★ / 9 ⑂ (as of 2026‑12‑09).  
- **Documentation:** 12‑page Quick‑Start, API reference generated with `leanpkg doc`, and a set of “cookbook” examples.  
- **Community events:**  
  - *Rust‑Lean Hackathon* (June 2026) – 15 participants, 4 prototype extensions submitted.  
  - Monthly “Verification Office Hours” on Discord (≈ 30 regular attendees).  
- **Outreach:** Two invited talks at RustConf 2026 and the International Conference on Formal Methods (FM 2026).  

The open‑source model ensures that any future extensions (e.g., unsafe‑code support) can be contributed by the broader Rust/Lean communities, reducing long‑term maintenance risk.

---  

## Risks