# Anneal: Formal Verification for Rust Programs in Lean 4  

*Published: December 2025 | Updated: December 2026*  

---  

## 1. Introduction  

Rust’s ownership system and borrow checker already guarantee **memory safety** for safe code.  However, many real‑world projects still need guarantees beyond what the compiler can prove:

* functional correctness of critical algorithms,  
* absence of undefined behaviour in `unsafe` blocks,  
* precise reasoning about panics, concurrency, and low‑level resource management.  

Formal verification can provide those guarantees, but existing Rust‑focused tools either:

| Tool | Approach | Automation | Proof Assistant |
|------|----------|------------|-----------------|
| **Prusti** | Viper‑based verification condition generator | High (auto‑prove simple specs) | None (SMT) |
| **Creusot** | Translation to Why3 | Medium | None (SMT) |
| **K‑Rust** | Symbolic execution in the K framework | Low | None |
| **RustBelt** | Hand‑written Coq proofs for core library | Very low | Coq |

These tools are valuable, yet they either rely on external SMT solvers (limiting expressiveness) or require heavyweight Coq developments.  **Anneal** takes a different route: it translates **Rust’s MIR** (Mid‑level Intermediate Representation) into **Lean 4** theorems, allowing developers to write and check proofs directly in Lean’s dependent type theory and to reuse the growing ecosystem of **mathlib4**.

---  

## 2. What Anneal Does  

* **MIR‑first translation** – Anneal works on the compiler‑generated MIR, i.e. after monomorphisation, borrow checking, and drop‑glue insertion.  This ensures that the semantics being verified are exactly the ones executed by the Rust runtime.  
* **Lean 4 backend** – MIR constructs are encoded as inductive types in Lean 4.  Each Rust statement yields one or more *proof obligations* (memory safety, functional correctness, panic‑freedom, etc.).  
* **Runtime model** – The `anneal-runtime` library supplies a Lean model of heap allocation, deallocation, panics, and a subset of concurrency primitives (e.g. `Mutex`, `Arc`).  These are axiomatized in a way that mirrors Rust’s semantics while remaining amenable to reasoning.  
* **Interactive proof development** – Users discharge obligations using Lean tactics, `mathlib4` lemmas, or custom Anneal lemmas.  The workflow is the same as any other Lean development: write a `.lean` file, run `lake build`, and get a machine‑checked proof.  

---  

## 3. Architecture & Verification Pipeline  

mermaid
flowchart TD
    A[Rust source] -->|rustc -Z unpretty=mir| B[MIR (text)]
    B --> C[Anneal Frontend]
    C --> D[CFG + abstract interpretation]
    D --> E[Proof‑obligation generator]
    E --> F[Lean 4 files]
    F --> G[Lean 4 + mathlib4]
    G --> H[Machine‑checked proofs]
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style H fill:#9f9,stroke:#333,stroke-width:2px


1. **MIR Extraction** – `rustc` (nightly) emits the typed MIR for a crate (`-Z unpretty=mir`).  The output includes all monomorphised functions, drop glue, and panic paths.  
2. **Frontend Processing** – Anneal parses the MIR, builds a control‑flow graph (CFG), and runs a lightweight abstract interpreter to infer *loop invariants* and *pre/post‑conditions* where the user has not supplied them.  
3. **Backend Translation** – Each MIR basic block is mapped to an inductive `MIR` datatype in Lean 4.  The translation is semantics‑preserving: the Lean interpreter of `MIR` reproduces the Rust execution model.  
4. **Proof Obligation Generation** – For every statement, Anneal emits Lean goals such as:  

   * `∀ mem, safe_alloc mem ptr size → …` (allocation safety)  
   * `∀ s, no_undef_behaviour s` (absence of UB)  
   * `∀ s, s ≠ panic → postcondition s` (panic‑freedom)  

5. **Proof Development** – Users write Lean tactics (or rely on `simp`, `linarith`, etc.) to discharge the goals.  The `anneal-runtime` library provides lemmas like `alloc_preserves_validity` and `mutex_lock_preserves_invariant`.  

---  

## 4. Current Status (December 2026)  

| Item | Value |
|------|-------|
| **Latest release** | **v0.8.0** (September 2026) |
| **Supported Rust features** | Safe Rust, `unsafe` blocks with raw pointers, `drop`, `panic!`, `Mutex`, `Arc`, `RwLock`. |
| **Unsupported / work‑in‑progress** | Full multi‑threaded memory model, async/await, SIMD intrinsics, automatic invariant synthesis for complex loops. |
| **License** | MIT **or** Apache‑2.0 (dual‑licensed) |
| **Repository** | <https://github.com/anneal-verification/anneal> |
| **Community** | 12 core contributors, 1.2 k GitHub stars, 150 forks (as of Dec 2026). |
| **Case studies** | *Ring* cryptographic library (partial verification of `mod_exp`), a minimal micro‑kernel component (`init.rs`).  Both are described in the project’s **blog** (see References). |

> **Caveat:** Anneal is still a research prototype.  The proofs it generates are *only as sound as the underlying Lean kernel* and the *faithfulness of the MIR‑to‑Lean translation*.  Independent audits are recommended before using Anneal‑verified code in production.

---  

## 5. Getting Started  

### 5.1 Prerequisites  

bash
# 1️⃣ Rust nightly (required for MIR output)
rustup toolchain install nightly-2026-12-01
rustup component add rust-src --toolchain nightly-2026-12-01
rustup default nightly-2026-12-01

# 2️⃣ Lean 4 (via elan)
curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh
# The following installs the 2026‑12‑01 Lean toolchain
elan toolchain install leanprover/lean4:2026-12-01
elan default leanprover/lean4:2026-12-01

# 3️⃣ Lake (Lean’s build tool) – installed automatically with Lean
lake --version   # should print a version ≥ 4.0.0


> **Tip:** The exact nightly dates may change; any nightly newer than `2026‑12‑01` that supports `-Z unpretty=mir` works.

### 5.2 Installing Anneal  

bash
# Clone the repository
git clone https://github.com/anneal-verification/anneal.git
cd anneal

# Build the Rust frontend (produces the `anneal-cli` binary)
cargo build --release --locked

# Build the Lean backend (requires lake)
cd anneal-backend
lake update   # fetches mathlib4 and anneal-runtime
lake build    # compiles the Lean library


The `anneal-cli` executable lives in `target/release/anneal-cli`.  Add it to your `PATH` for convenience:

bash
export PATH=$PWD/target/release:$PATH


### 5.3 Verifying a Minimal Example  

**Rust source (`src/lib.rs`):**

rust
pub fn add(a: u32, b: u32) -> u32 {
    a + b
}


1. **Emit MIR**  

   bash
   rustc +nightly-2026-12-01 -Z unpretty=mir src/lib.rs > add.mir
   

2. **Run Anneal**  

   bash
   anneal-cli translate add.mir --out add.lean
   

   This creates `add.lean`, which contains:

   * an inductive `MIR` representation of `add`,
   * a generated goal `theorem add_correct : ∀ a b, add a b = a + b`.

3. **Discharge the goal in Lean**  

   bash
   lake env lean --run add.lean
   

   The file already contains a short proof:

   lean
   theorem add_correct (a b : UInt32) : add a b = a + b := by
     unfold add
     simp
   

   Lean reports `add_correct` as **proved**.  The proof is now part of the *machine‑checked* artifact.

---  

## 6. Comparison with Related Tools  

| Feature | Anneal | Prusti | Creusot | K‑Rust | RustBelt |
|---------|--------|--------|---------|--------|----------|
| **Verification target** | MIR → Lean 4 | Rust → Viper (SMT) | Rust → Why3 (SMT) | Rust → K (rewriting) | Core library (Coq) |
| **Proof assistant** | Lean 4 (dependent types) | None (SMT) | None (SMT) | None | Coq |
| **Automation level** | Low‑to‑medium (user‑written tactics) | High (auto‑prove simple specs) | Medium | Low | Very low (hand‑written) |
| **Supported language features** | Safe Rust + subset of `unsafe`; `Mutex`, `Arc` | Safe Rust + limited `unsafe` | Safe Rust + some `unsafe` | Full Rust (experimental) | Core library only |
| **Scalability** | Prototype (v0.8) – works on small crates (≤ 5 k LOC) | Good for medium crates (≤ 10 k LOC) | Similar to Prusti | Research‑grade, slower | Very small (proof of concept) |
| **Ecosystem integration** | Leverages `mathlib4` for arithmetic, data structures | Viper + Z3 | Why3 + Z3 | K framework | Coq standard library |
| **License** | MIT/Apache‑2.0 | MIT | MIT | BSD‑3 | Apache‑2.0 |

Anneal’s unique selling point is **deep integration with a modern proof assistant** (Lean 4), which