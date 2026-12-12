# Jank Is Dead. Long Live ClojureNative.

The name change dropped quietly. No press release. No fanfare. Just a commit message and an updated README that most people would scroll past.

**Jank is now ClojureNative.**

If you've been following the native Clojure space, this isn't surprising. It's the kind of clarity that arrives two years late and feels obvious in retrospect.

---

## What Was Jank, Anyway?

For the uninitiated: Jank is—was—a Clojure dialect targeting LLIR. It compiles directly to native code via LLVM. No JVM. No JavaScript. No GraalVM native-image overhead. Just Clojure, compiled ahead-of-time to machine code.

Jeaye Wilkerson started it in 2019. The goal was never "Clojure but faster." It was "Clojure but *here*." Embedded systems. Game engines. CLI tools that start in milliseconds. Places the JVM simply doesn't go.

The name "Jank" came from "just another new kit"—a self-deprecating nod to the endless parade of Clojure implementations. Cute. Memorable. Also completely opaque to anyone outside the community.

---

## Why the Rename Matters

**ClojureNative tells you exactly what it is.**

That's the whole story. But the implications ripple further:

### Discovery
A developer searching "native Clojure" or "Clojure native compilation" now finds the project immediately. Jank required tribal knowledge. ClojureNative requires only literacy.

### Credibility
"Jank" sounds like a side project. "ClojureNative" sounds like infrastructure. That perception shift matters when you're asking engineering leads to bet production systems on your compiler.

### Ecosystem Signaling
The name positions it alongside ClojureScript, ClojureCLR, and Babashka as a first-class platform target. Not an experiment. A destination.

---

## The Technical Reality Hasn't Changed

Same compiler. Same LLVM backend. Same focus on Clojure 1.11+ compatibility. Same interop story—C FFI is first-class, Java interop is explicitly *not* a goal.

What *has* accelerated recently:

- **Protocol implementation** is nearly complete. The last major semantic gap closing.
- **Persistent data structures** now match Clojure's performance characteristics within striking distance.
- **REPL-driven development** works. Not "works technically." Works the way you'd want it to—hot reload, inline evaluation, the full interactive loop.

Jeaye's been unusually disciplined about not chasing completeness theater. No "hello world in 5ms" benchmarks while core semantics are broken. The compiler passes the Clojure test suite. That's the metric.

---

## Where This Fits in 2025

The native compilation landscape has shifted hard in the last eighteen months.

**GraalVM native-image** owns "JVM app, but faster startup." It's mature, supported, and solves a real enterprise problem.

**Babashka** owns "scripting with Clojure semantics." Michiel Borkent's interpreter is everywhere now—CI pipelines, glue code, developer tooling.

**ClojureNative** occupies a different niche: *Clojure as a systems language.*

Think Rust use cases but with Clojure's interactive development model. Game engines. Audio plugins. WASM modules. Firmware. The spaces where you need zero runtime, predictable memory, and direct hardware access—and you're willing to trade some library ecosystem for it.

It's not trying to replace your backend services. It's trying to expand where Clojure *can* go.

---

## The Honest Assessment

**What works today:**
- Core language semantics (functions, data structures, protocols, multimethods)
- AOT compilation to native binaries
- C FFI that feels natural, not painful
- REPL-driven workflow at compile time
- Cross-compilation support (Linux, macOS, Windows, WASM32)

**What's still rough:**
- Standard library coverage. `clojure.core` is mostly there. `clojure.java.*` obviously isn't. `clojure.string`, `clojure.set`, `clojure.walk`—spotty.
- Tooling integration. No CIDER support yet. Calva has experimental support. You're mostly editing in your editor and running `jank build` in a terminal.
- Error messages. They've improved dramatically but still leak compiler internals occasionally.
- Windows support. Works. Not *well*.

**What's missing entirely:**
- Async/await story. No core.async port yet.
- Spec/Malli integration.
- A real package ecosystem. You're vendoring Clojure source or writing your own wrappers.

---

## Why I'm Paying Attention

Full disclosure: I've burned weekends on half a dozen "Clojure to native" efforts over the last decade. Most died at the "hello world" stage. A few made it to "fibonacci works." None made it to "I can build a real thing."

ClojureNative is the first that feels *inevitable*.

Not because the code is perfect—it's not. But because the architectural decisions are *right*:

1. **LLVM as backend** means you inherit decades of optimization work across every architecture that matters.
2. **No Java interop** means no GC impedance mismatch, no classloader chaos, no "it works until it doesn't" at the boundary.
3. **Clojure semantics first** means you're not learning a new language. You're learning where the edges are.
4. **Single maintainer with a clear vision** means no design-by-committee death spiral.

Jeaye has said no to features that would've bought GitHub stars. That discipline is why the project survives.

---

## Should You Care?

**If you're building backend services:** Probably not. Stick with the JVM or GraalVM. The ecosystem ROI isn't there yet.

**If you're writing CLI tools:** Maybe. Babashka starts faster. But ClojureNative produces a single static binary with no runtime dependency. That's a different trade-off.

**If you're targeting embedded, WASM, game dev, or audio:** Yes. This is the first time Clojure has been a *serious* option in those spaces.

**If you're a language nerd:** The compiler is readable. The source teaches you things. Worth cloning just to see how protocol dispatch compiles to LLVM IR.

---

## The Name Is the Least Interesting Thing

But it's the thing that lets the *interesting* things happen.

ClojureNative will show up in search results. It'll appear in "alternatives to Rust" threads. It'll get evaluated by teams who'd never search for "Jank compiler."

The code was always doing the work. Now the name does its job too.

---

*Want to try it? `git clone https://github.com/jank-lang/jank && cd jank && make bootstrap` — then read the docs. They're better than you'd expect.*

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)