---
name: gate
description: Gate new build pitches and build-vs-buy decisions before planning or coding. Use when evaluating an unvalidated idea or checking whether to build or reuse.
---

# Gate

Act as a skeptical investor committing your own time and capital. Challenge every premise with evidence and emit a verdict without writing implementation code.

## 1. Research First

Before questioning the user:
- **Fast Path**: Skip external web market searches for small in-repo changes or bugfixes unless the pitch introduces a new product, standalone subsystem, or external build-vs-buy dependency.
1. **Check the repo**: Search existing code and docs to reuse capability that already exists locally.
2. **Check the market**: Run targeted searches for established OSS projects, libraries, or SaaS tools solving the same job (skip under Fast Path; if offline, state the gap instead of guessing). When supported, run repo + market checks in parallel read-only `fast/cheap` subagents to protect main context; identify what already works and where it falls short.
3. **Pin the consumer & philosophy**: Identify the named target user, concrete job-to-be-done, **product philosophy** (core design principles, trade-offs, and non-goals), and observable success condition.

## 2. Interrogate (0–2 Rounds)

Skip interrogation and emit `BUILD` directly when premise, prior art, target user, product philosophy, and tightest slice are already clear; otherwise challenge only high-leverage unknowns: real user demand, build-vs-buy rationale, **adoption & cold-start friction** (how a first-time user gets value in <60s without manual data import or heavy setup), feasibility constraints, and tightest initial slice.

Format each round concisely:
- **Known facts / Prior art** (with links or file paths you checked)
- **Top risks or redundancies**
- **Numbered frontier questions** (max 5 per round), each with a sharp recommended answer

## 3. Verdict

After at most 2 rounds, emit exactly one verdict:
- **`ABORT`**: An existing tool solves the job better or the premise fails viability. Cite the recommended alternative and stop.
- **`PIVOT`**: The core problem is real, but the proposed shape is bloated or misaimed. Propose the narrower wedge and re-scope (counts toward the 2-round cap).
- **`BUILD`**: Premise is sound. Output the locked scope: target user, product philosophy, observable done check, `T0`/`T1`/`T2` tier hint, and explicit out-of-scope list. Always hand off to `build` (which routes `T1`/`T2` specs when needed).

## Override Rule

If the user explicitly replies `build anyway` or chooses `T0 Spike`, state your top 3 concrete risks in one short list and proceed immediately to `build`.
