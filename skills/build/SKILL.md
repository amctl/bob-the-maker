---
name: build
description: Route locked scopes to T0/T1/T2 workflows and choose stack defaults. Use when starting implementation, picking architecture depth, or selecting tech.
---

# Build

Turn a locked scope into working, consumer-ready software with minimal tokens and strict scope control.

## 1. Classify the Tier

State the tier (`T0`, `T1`, or `T2`) and a one-line rationale before writing code. For `T1`/`T2`, route ambiguous requirements through `grilling` / `to-spec` if installed, and load [references/slice-contract.md](references/slice-contract.md) (including its inline-first subagent & model-tiering rules when splitting work).

- **`T0` Spike**: Throwaway vertical slice answering one feasibility or UX question. Route to `prototype` if installed, else build the smallest runnable path directly.
- **`T1` Boring Monolith (Default)**: Production-grade single-deploy app (`0–10k` users). Design deep modules (`codebase-design` if installed), build test-first slices (`tdd` / `implement` if installed, else write failing tests first), and close with `code-review` when installed.
- **`T2` Data-Intensive (`DDIA`)**: Activated only when verified load, latency, durability, or consistency requirements demand distributed patterns. Read [references/ddia-checklist.md](references/ddia-checklist.md) and record architectural trade-offs as ADRs in `docs/adr/`.

## 2. Pick Stack via Tech Radar

Consult repo-local `docs/agents/tech-radar.md` (if present) and [references/tech-radar.md](references/tech-radar.md) first.

When a task hits a live-research trigger in the radar or falls outside its defaults, run a fresh-context primary-source lookup (`research` if installed, else targeted official-doc search).

## 3. Strict Scope Lock

Implement strictly the locked scope and defer extra ideas.
- Record valuable follow-ups (extra settings, refactors, QoL polish, future scale hooks) under a `Recommendations` section in your final response.
- Build recommended items only after explicit user approval.

## 4. Verify & Ship Before Claiming Done

1. Run typecheck, lint, and automated tests for every changed slice.
2. Run a **Consumer E2E Smoke Check** against the real built artifact/CLI/browser flow (first-run/empty state, happy path, invalid input/error recovery).
3. For `T1`/`T2`, verify **Ship Readiness**: clean-start `.env.example`, DB migration/seed from empty state, README run command, and health check.
4. Prompt the user to run `/persona-review` at user-facing slice milestones.
