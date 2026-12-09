# Anneal: Formal Verification for Rust Programs in Lean 4 — A Research Prospectus

*Published: December 2026 | Technical Deep Dive*

---

## Executive Summary

**Anneal** is a **research-stage prototype** exploring the translation of Rust programs into Lean 4 theorems for machine-checked verification of functional correctness, memory safety, and absence of undefined behavior. Unlike production-grade Rust verification tools (Prusti, Creusot, Kani), Anneal targets **Lean 4**—a dependently typed theorem prover with a powerful metaprogramming framework and a rapidly growing mathematical library (Mathlib, >1.5M LOC as of 2026).

> **Status clarification**: As of December 2026, Anneal exists only as a **proof-of-concept implementation** developed by a small academic/industrial research group. No public release, crate publication, or comprehensive documentation exists. The component names below (`anneal-frontend`, `anneal-translate`, `anneal-prelude`) denote *planned* architectural boundaries, not published crates. This article describes the *design intent* and *current prototype capabilities*, not a mature toolchain.

---

## 1. Why This Matters Now

| Driver | Context |
|--------|---------|
| **Rust adoption in critical infrastructure** | Linux kernel (Rust support merged 2022), Android, AWS, Cloudflare, NSA "memory-safe languages" mandate (2022) |
| **Formal verification talent gap** | Coq/Isabelle experts remain scarce; Lean 4's growing community and Mathlib change the economics of proof engineering |
| **Supply-chain trust demands** | Post-SolarWinds (2020), post-HashiCorp HCP breach (2024), downstream consumers increasingly demand *proof artifacts*, not just test coverage |
| **Lean 4 maturity as a backend** | Lean 4 (2023) added native code generation, hygienic macros, and a performant runtime—making it viable as a verification *backend*, not just a proof assistant |
| **Regulatory pressure** | EU Cyber Resilience Act (2024), US ONCD memory-safety report (2024), and emerging liability frameworks incentivize machine-checked guarantees |

---

## 2. Architecture Overview

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────┐     ┌──────────────────┐
│  Rust Source │────▶│  MIR Extraction  │────▶│  Lean 4 AST Gen │────▶│  Lean 4 Theorems │
│  (crate)     │     │  (rustc_driver)  │     │  (procedural)   │     │  + Proof Obligs  │
└─────────────┘     └──────────────────┘     └─────────────────┘     └────────┬─────────┘
                                                                               │
                    ┌──────────────────────────────────────────────────────────┘
                    ▼
         ┌─────────────────────┐     ┌──────────────────┐     ┌──────────────────┐
         │  Proof Engineering  │────▶│  `lake build`    │────▶│  Verified Artifact │
         │  (tactics, `have`,  │     │  (type-checks    │     │  (Lean 4 object   │
         │   `sorry` removal)  │     │   all theorems)  │     │   file + proof)    │
         └─────────────────────┘     └──────────────────┘     └──────────────────┘
```

### 2.1 Core Components (Planned Architecture)

| Component | Technology | Purpose | Prototype Status (Dec 2026) |
|-----------|------------|---------|----------------------------|
| **`anneal-frontend`** | Rust `proc-macro` + `rustc_driver` crate | Lowers Rust MIR to a typed intermediate representation (AnnealIR) capturing ownership, lifetimes, and `unsafe` boundaries | **Partial**: MIR extraction works for a subset of safe Rust (no async, no GATs, limited trait resolution). `unsafe` blocks are rejected or modeled as axioms. |
| **`anneal-translate`** | Lean 4 metaprogram (`Elab` monad) | Emits Lean 4 definitions mirroring Rust semantics: affine types for ownership, lifetime parameters as type-level indices, `unsafe` as `Classical.choice`-guarded primitives | **Early**: Translates a core calculus (functions, structs, enums, pattern matching, basic loops). Borrow-checker correspondence proof *not yet mechanized*. |
| **`anneal-prelude`** | Lean 4 library (`Anneal.Prelude`) | Provides the semantic foundation: `Owned<T>`, `Borrow<'a, T>`, `MutBorrow<'a, T>`, `UnsafeCell<T>`, memory model axioms, and a small-step operational semantics for AnnealIR | **In progress**: Core ownership/borrow types defined. Memory model (stack/heap separation, provenance) is *axiomatized*, not proven sound w.r.t. Rust's stacked borrows. |
| **`anneal-extract`** | Lean 4 `Meta` programs + C FFI | Extracts verified Lean 4 functions back to Rust (via C ABI) or to standalone binaries, preserving proof terms as runtime checks (optional) | **Not started**: Design phase only. Depends on Lean 4's codegen stability and a verified Rust ABI model. |
| **`anneal-cli`** | Rust binary (`cargo-anneal`) | Orchestrates the pipeline: `cargo annex verify` → generates Lean 4 project → runs `lake build` → reports proof status per function | **Skeleton**: Wraps `rustc_driver` + `lake` invocation. No incremental verification, no