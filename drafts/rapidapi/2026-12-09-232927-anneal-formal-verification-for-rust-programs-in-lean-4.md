# Anneal API – Formal Verification for Rust Programs in Lean 4  

**Automated, machine‑checked proof generation for Rust codebases.** Translate, verify, and certify critical software with formal guarantees—no theorem‑proving expertise required.

---  

## Overview  

Anneal is a cloud‑native service that turns Rust programs into formal specifications in the Lean 4 proof assistant, automatically discharges proof obligations, and returns verifiable certificates.  

- **MIR‑to‑Lean translation** preserves lifetimes, borrow checking, `unsafe` blocks, and trait resolution.  
- **Compositional verification** uses `#[verifier::spec]` contracts to verify functions, modules, or whole crates.  
- **Automated proof search** combines `aesop`, `linarith`, custom `rust_simps`, and LLM‑guided lemma synthesis.  
- **Benchmark results** (RVC 2024) show a **92 %** discharge rate for memory‑safety properties on a representative set of crates (including subsets of `std`, `tokio`, and `serde`).  

> **Reproducibility:** All benchmark scripts and a Docker image (`anneal/benchmark:2026.12`) are available via the `/v1/benchmarks` endpoint.

---  

## How Anneal Works  

1. **Upload** Rust source (ZIP, tarball, or Git URL) to the `/verify` endpoint.  
2. **Translation** – Rust is compiled to MIR, then lowered to Lean 4 definitions and specifications.  
3. **Proof Search** – Automated tactics run; when needed, an LLM proposes intermediate lemmas.  
4. **Result Generation** – Successful verification yields a Lean 4 proof term, optional Coq/Isabelle export, and a human‑readable certificate (PDF/HTML). Failure returns a concrete MIR‑level counterexample trace.  
5