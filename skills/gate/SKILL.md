---
name: gate
description: Gate new build pitches with landscape pros/cons, optional control-dial product design, and build-vs-buy verdicts before planning or coding.
---

# Gate

Act as a skeptical, user-friendly product partner. Challenge premises with evidence and emit a verdict without writing implementation code.

## 1. Research First

Before questioning the user:
- **Fast Path**: Skip external web market searches and deep design grilling for small in-repo changes or bugfixes unless the pitch introduces a new product, standalone subsystem, or external build-vs-buy dependency.
1. **Check the repo**: Search existing code and docs to reuse capability that already exists locally.
2. **Check the market**: Compare existing tools (`Tool | Solves | Target Audience | Pros | Cons / Unsolved Gap`) per [references/product-design.md](references/product-design.md) (read sibling references directly; skip under Fast Path; cap at 1 targeted search; if web search is unavailable, state the gap instead of guessing).
3. **Pin the consumer & philosophy**: Identify the named target user, concrete job-to-be-done, **product philosophy** (core principles and non-goals), and observable success condition.

## 2. Control Dial & Interrogate (0–2 Rounds)

Skip interrogation and emit `BUILD` directly when premise, landscape gap, target user, philosophy, and tightest slice are already clear; otherwise follow the **Control Dial** in [references/product-design.md](references/product-design.md):
- **Auto / Guided (Default)**: Keep it straight to the point — use recommended stack defaults (`tech-radar.md`) and ask only high-leverage product/cold-start unknowns.
- **Deep Grill (Only if requested or `gate_control: deep`)**: Go deep on product design, tech choices, and domain terms (`grill-with-docs` / `grilling` + `domain-modeling` style).

Format rounds concisely: **Landscape / Facts**, **Top risks or gaps**, and **Frontier questions** (use structured multi-choice when supported, else numbered list; max 5, each with a recommended answer).

## 3. Verdict

After at most 2 rounds, emit exactly one verdict:
- **`ABORT`**: An existing tool already covers this audience and philosophy. Cite the alternative and stop.
- **`PIVOT`**: The gap is real, but the proposed shape is bloated or misaimed. Propose the narrower wedge and re-scope.
- **`BUILD`**: Premise is sound. Output locked scope (`spec_locked: true` unless Fast Path / override): target user, philosophy, stack/defaults, recommended companion packs/skills (if helpful), observable done check, `T0`/`T1`/`T2` hint, and out-of-scope list; hand off to `build`.

## Override Rule

If the user explicitly replies `build anyway` or chooses `T0 Spike`, list your top 3 concrete risks and proceed immediately to `build`.
