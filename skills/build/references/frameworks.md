# Cross-Framework Routing & Intent Glue

Load this reference during `build` when companion frameworks (`mattpocock/skills`, `obra/superpowers`, `pbakaus/impeccable`) are installed or when translating user intent across them.

## Lifecycle Routing (Use What Is Installed; Fallback Otherwise)

| Phase | Primary Framework Choice | Bob Standalone Fallback |
| :--- | :--- | :--- |
| **Premise & Build-vs-Buy** | `gate` (always first) | — |
| **Spec & Task Breakdown** | `mattpocock` (`grilling` -> `to-spec` -> `to-tickets`) or `superpowers` (`brainstorming` -> `writing-plans`) | [slice-contract.md](slice-contract.md) |
| **Implementation & TDD** | `mattpocock` (`tdd` / `implement` / `codebase-design`) or `superpowers` (`subagent-driven-development`) | [slice-contract.md](slice-contract.md) |
| **UI Design & Polish** | `impeccable` (`/impeccable init` -> `DESIGN.md`, `/polish`, `/distill`, `audit`) | [tech-radar.md](tech-radar.md) semantic CSS/Tailwind |
| **Code & UX Verification** | `code-review` + `/persona-review` | Final diff self-review + `/persona-review` |

## Intent-Translation Brief (Pass Into Downstream Frameworks)

Users often give fuzzy prompts; before invoking `grilling`, `superpowers`, or `impeccable`, synthesize a crisp 4-part handoff from `gate`, [tech-radar.md](tech-radar.md), and `~/.config/bob-the-maker/settings.md` (if present):

1. **Target User & JTBD**: Named user and concrete workflow problem.
2. **Product Philosophy & Non-Goals**: Core trade-offs and what we refuse to build.
3. **Locked Tier & Slice Scope**: `T0`/`T1`/`T2`, exact slice boundary, and deferred `Recommendations`.
4. **Design & Stack Constraints**: User/repo defaults (`DESIGN.md`, `ui_preferences`, `stack_preferences`).

## Conflict, Recommendation & Setup Rule

- **Spec-locked seam handoff**: When `gate` emitted `spec_locked: true` in `auto` mode, state the proposed `tdd` test seams and start Slice 1 immediately (confirm seams only under `deep` mode or ambiguous boundaries).
- **Recommend when missing**: If a slice matches a companion pack that isn't installed (UI/frontend -> `pbakaus/impeccable`; multi-ticket spec/TDD -> `mattpocock/skills`; Claude plugin TDD loop -> `obra/superpowers`), recommend it once with `/setup` or `scripts/install.sh --with <pack>` while running Bob's standalone fallback immediately.
- Do not run both `mattpocock` and `superpowers` planners on the same slice; pick one workflow per slice (prefer `mattpocock` for ticket/spec flows and `superpowers` for Claude plugin loops).
- Never duplicate downstream skill instructions inside Bob; invoke or guide the user directly to the right command (`/polish`, `/to-spec`, `/persona-review`).
