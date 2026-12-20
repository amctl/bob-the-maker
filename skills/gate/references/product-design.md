# Product Design & Landscape Guide

Load this reference in `gate` for non-Fast-Path pitches (skip for small in-repo fixes or `build anyway` / `T0 Spike` overrides).

## 1. Control Dial (Ask Before Deep Questioning)

Unless specified in the prompt or `gate_control` in `settings.md` (`~/.config/bob-the-maker/settings.md` or `docs/agents/settings.md`), ask one upfront question:
- **"Want full control over tech & deep design tradeoffs, or should I use recommended defaults and keep this straight to the point?"**
  - **Auto / Guided (`auto`, default)**: Pin Target User, Product Philosophy, Landscape Matrix, recommended stack from [tech-radar.md](../../build/references/tech-radar.md) (central DB + SSE for `T1` cross-device sync), fitting companion packs, and tightest slice (keep table-stakes CRUD like edit/delete/basic filter in V1; defer extras) — no tech interrogation.
  - **Deep Grill (`deep`, on request)**: Complement `grill-with-docs` — run `grilling` + `domain-modeling` if installed (else ask structured product-design, failure-state, tech-tradeoff, and glossary questions) and record settled decisions (`PLAN.md`, `GLOSSARY.md`, `docs/adr/`).

## 2. Landscape Matrix (Replace Binary Build-vs-Buy)

For non-Fast-Path ideas, compare real alternatives before judging:

| Tool | Solves | Target Audience | Pros | Cons / Unsolved Gap |
| :--- | :--- | :--- | :--- | :--- |
| `<Tool>` | `<Core job>` | `<Who it fits>` | `<Strengths>` | `<Where it falls short>` |

Emit `ABORT` only when an existing tool already fits the exact Target User and Product Philosophy cleanly; otherwise anchor the pitch on the concrete gap.

## 3. Recommend Fitting Frameworks & Skills

Based on what the user is building/designing, recommend useful missing packs on `BUILD` (while keeping standalone fallbacks ready):
- **Frontend / UI product**: `pbakaus/impeccable` (`/impeccable init`, `/polish`, `audit`)
- **Multi-slice specs & TDD**: `mattpocock/skills` (`grilling`, `to-spec`, `tdd`, `code-review`)
- **Claude plugin TDD loop**: `obra/superpowers` (`brainstorming`, `writing-plans`)
