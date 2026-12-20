---
name: build
description: Route locked scopes to T0/T1/T2 workflows and choose stack defaults. Use when starting implementation, picking architecture depth, or selecting tech.
---

# Build

Turn a locked scope into working, consumer-ready software with minimal tokens and strict scope control.

## 1. Classify the Tier

State the tier (`T0`, `T1`, or `T2`) and a one-line rationale before writing code. For `T1`/`T2`, skip redundant `grilling`/`brainstorming` if `gate` emitted `spec_locked: true`; otherwise route ambiguous requirements through `grilling` / `to-spec` (or `superpowers`) if installed, and load [references/slice-contract.md](references/slice-contract.md) (including inline-first subagent & model-tiering rules). When routing or translating user intent across companion frameworks (`mattpocock/skills`, `superpowers`, `impeccable`), consult [references/frameworks.md](references/frameworks.md).

- **`T0` Spike**: Throwaway vertical slice answering one feasibility or UX question. Route to `prototype` if installed, else build the smallest runnable path directly.
- **`T1` Boring Monolith (Default)**: Production-grade single-deploy app (`0–10k` users). Design deep modules (`codebase-design` if installed), build test-first slices (`tdd` / `implement` if installed, else write failing tests first), and close with `code-review` (when installed in a git repo, else self-review).
- **`T2` Data-Intensive (`DDIA`)**: Activated only when verified load, latency, durability, or consistency requirements demand distributed patterns. Read [references/ddia-checklist.md](references/ddia-checklist.md) and record architectural trade-offs as ADRs in `docs/adr/`.

## 2. Pick Stack via Tech Radar

Consult repo-local `docs/agents/tech-radar.md` (if present) and [references/tech-radar.md](references/tech-radar.md) first (read sibling references directly rather than listing symlinked dirs); probe runtimes in one batched command (`command -v node deno bun python3 go cargo git`) before locking stack.

When a task hits a live-research trigger or needs current package/API versions, run a fresh-context primary-source lookup (`research` if installed, else targeted official-doc search).

## 3. Strict Scope Lock

Implement strictly the locked scope and defer extra ideas.
- Record valuable follow-ups (extra settings, refactors, QoL polish, future scale hooks) under `Recommendations` in your final response (and in `PLAN.md`/`PROGRESS.md` on multi-session projects).
- Build recommended items only after explicit user approval.

## 4. Verify, Clean & Loop Until Done

1. Run automated tests (plus configured typecheck/lint) for every changed slice.
2. **Hygiene & honesty check**: Scan the diff for hardcoded secrets, tokens in URLs, magic paths/config, silent 200 fallbacks on missing static assets, and unescaped CSV/HTML; remove unused imports, dead code, and scratch/temp files; verify docs/versions reflect actual observed state.
3. Run a **Consumer E2E Smoke Check** against the real built artifact/CLI/browser flow (first-run/empty state, happy path, invalid input/error recovery; if Playwright/browser is absent, syntax-check client JS via `deno check`/`node --check` and verify HTML IDs match JS selectors).
4. For `T1`/`T2`, verify **Ship Readiness** where applicable: clean-start `.env.example` + actual `.env` loading/docs (noting LAN HTTP vs `Secure` cookie caveats), versioned/idempotent DB migration/seed from empty state (if persisted), README run/install command, and health check (if long-running service).
5. **Milestone loop**: On every user-facing milestone or final handoff, prompt `/persona-review` (or run a 1-persona `quick` review automatically when `auto_persona_review: quick` in `settings.md`), present `Recommendations`, and pause for user approval before starting the next slice (updating `PLAN.md`/`PROGRESS.md` + fresh-chat reset on multi-session work).
