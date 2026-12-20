# Slice Contract & Continuity (`T1` / `T2`)

Load this contract before implementing `T1` or `T2` builds.

## Vertical Slice Contract

Define three elements before coding each slice:
- **User -> Action -> Visible Outcome**: who triggers the flow, what they do, and the exact observable result.
- **First-Run / Empty / Error UX**: clean empty state, plain-English validation/recovery (free of internal jargon), and safe defaults.
- **Runnable E2E Check**: a real CLI command, HTTP request, or browser flow against the built artifact (not mocked unit tests alone).
- **Slice Sizing**: keep small single-package utilities/CLIs to 1–2 cohesive slices; reserve 3–4+ slices for multi-subsystem apps.

## Standalone Fallbacks

When companion skills (`tdd`, `codebase-design`, `code-review`) are not installed, apply these defaults directly:
- **Vertical slice end-to-end**: wire UI/CLI -> domain -> persistence per slice instead of building isolated horizontal layers.
- **Deep module behind narrow seam**: hide internal complexity behind a small interface with minimal parameters and explicit errors.
- **Failing test first**: write each cohesive slice's failing test first, implement the slice end-to-end, and run tests + typecheck/lint once per slice (avoid single-function micro-loops).
- **Final diff self-review**: inspect the full diff for dead code, scope creep, hardcoded secrets/URLs/magic values, temp files, missing edge cases, and unverified claims before claiming done.

## Multi-Session Continuity

- **Single-session tasks**: zero file overhead (do not create `PLAN.md` or `PROGRESS.md`).
- **Multi-session `T1`/`T2` projects**: maintain one lean living file (`PLAN.md` or `PROGRESS.md`) with:
  1. Locked target user, **product philosophy**, and top-level done check.
  2. **Important Files** index (key paths & roles so fresh chats skip broad re-discovery).
  3. Ordered `[x]` / `[ ]` slices, runnable E2E checks, and deferred `Recommendations` (never auto-implemented).
- **Fresh-chat boundary reset**: after a major slice lands (or context grows heavy), clean temp/scratch artifacts, update `PLAN.md`/`PROGRESS.md`, invoke `handoff` if installed (else write a concise next-slice prompt), and start the next slice in a fresh chat to cut cost and prevent context rot.

## Subagent & Model Tiering

- **Inline by default**: keep single-file edits, small lookups, and coupled changes in the main thread (subagents add startup + re-read overhead).
- **Use subagents** only for noisy context isolation (~1k+ lines of search/logs) or 3+ independent tracks, passing only the required files and slice goal.
- **Parallel safety**: parallelize read-only research, checks, and reviews freely; parallelize writes **only** with strictly disjoint file/module ownership (otherwise serialize).
- **Intent-based model tiers** *(map to active harness, e.g. `fast/cheap`: `flash`/`flash_lite`/`haiku`, `primary`: `inherit`/`pro`/`opus`)*:
  - `fast/cheap`: read-only discovery, doc/prior-art lookup, test/lint sweeps, mechanical single-file edits.
  - `primary`: `gate` verdicts, module seams, ambiguous debugging, cross-module integration.
- **No-subagent fallback**: on harnesses without subagents (`pi`), run tracks sequentially or in clean fresh sessions.
