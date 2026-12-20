# Bob the Maker — Master Plan

A token-frugal, skeptical product and engineering skill wedge for coding agent harnesses (`pi`, Antigravity/`agy`, Claude Code, Codex), built in the style of [mattpocock/skills](https://github.com/mattpocock/skills) and compliant with the [agentskills.io](https://agentskills.io) specification.

## 1. Thesis & Wedge

Existing skill packs (`mattpocock/skills`, `obra/superpowers`, `GSD`, `BMAD`, `Spec-Kit`) already solve Socratic grilling, specs, ticket graphs, TDD, git worktrees, handoff, and code review. **Bob the Maker** builds only the missing four-part delta and delegates the rest to `mattpocock/skills` (`grilling`, `prototype`, `research`, `to-spec`, `implement`, `tdd`, `codebase-design`, `domain-modeling`, `code-review`, `handoff`):

1. **`gate`**: Adversarial premise, competitor, and build-vs-buy check before code is written.
2. **`build`**: Complexity-calibrated workflow router (`T0` / `T1` / `T2`) and strict post-gate scope control.
3. **`references/tech-radar.md`**: Single `<100`-line stack decision index replacing repeated library searches.
4. **`persona-review`**: Milestone UX critique across configurable target-user personas (`2–3` by default, `1` in quick mode, or `1–5` with `core`/`balanced`/`broad` spread and `specific`/`exploratory` style), run on explicit invocation.

---

## 2. Operating Rules

Each rule has one authoritative home here; skill files reference rather than restate them.

1. **Adversarial Pre-Commitment, Obedient Post-Commitment**
   - **Pre-commitment**: Challenge user value, feasibility, cold-start/adoption friction, **product philosophy** (core trade-offs/non-goals), and existing OSS/SaaS alternatives in 1–2 sharp rounds (with a Fast Path skipping web market search for small in-repo changes), emitting `ABORT`, `PIVOT`, or `BUILD` (always handing off `BUILD` to `build`, which routes `grilling`/`to-spec` for `T1`/`T2` when needed).
   - **Override**: State risks once; proceed immediately when the user explicitly overrides (`build anyway` or `T0 Spike`).
   - **Post-commitment**: Implement strictly the locked scope in milestone-checkpointed loops (`slice -> hygiene/E2E verify -> /persona-review -> fix/approve Recommendations -> clean temp files & fresh-chat reset -> next slice`). Track multi-session slices, philosophy, and **Important Files** in `PLAN.md`/`PROGRESS.md`, log extras under `Recommendations`, and build them only when approved.

2. **Calibrated Engineering Tiers (`T0` / `T1` / `T2`)**
   - **`T0` Spike**: Build a throwaway vertical slice directly from the prompt (`prototype` if installed, else smallest runnable path) to settle a feasibility or UX question.
   - **`T1` Boring Monolith (Default)**: Production-grade single-deploy app (`0–10k` users) using **deep modules**, clean **seams** (`codebase-design`), automated tests (`tdd` or standalone failing-tests-first fallback), and explicit error handling, with standalone fallbacks when companion skills are absent.
   - **`T2` Data-Intensive (`DDIA`)**: Triggered only when concrete load, latency, durability, or consistency math requires distributed architecture. Discloses `references/ddia-checklist.md` (partitioning, replication lag, idempotency, backpressure, schema evolution, observability) and records ADRs in `docs/adr/`.

3. **Consumer, Philosophy & Outcome First**
   - Lock a named target user, **product philosophy**, job-to-be-done, and observable verification check (`references/slice-contract.md` for `T1`/`T2`) before implementation.
   - Ship an end-to-end usable vertical slice per iteration, verified by **hygiene & honesty checks** (no hardcoded secrets/URLs/tokens-in-URL/magic config, proper 404s on missing assets, dead/temp file cleanup, live-verified versions & observed status), a **Consumer E2E Smoke Check** against the real built artifact, and (`T1`/`T2`) applicable **Ship Readiness** checks (`.env.example` + `.env` load/LAN caveats when env-configured, versioned migration/seed from empty state when persisted, README run/install command, health check when running a service).

4. **Token Economy**
   - Follow `agentskills.io` 3-stage progressive disclosure: compact YAML frontmatter (`name` <= 64 chars, `description` <= 1024 chars), lean `SKILL.md` bodies (`<= 50` lines), and sibling `references/` behind sharp branch pointers (`tech-radar.md` `< 100` lines; `slice-contract.md`, `ddia-checklist.md`, `frameworks.md`, `gate/references/product-design.md`, `setup/references/settings.md`, and `setup/references/power-tools.md` `< 50` lines), enforced by `scripts/validate-skills.py`.
   - Keep persistent stack docs to one `<100`-line `references/tech-radar.md` (`problem -> boring default -> live-doc trigger`) plus unsearchable local truth (ADRs in `docs/adr/` and rejected-stack postmortems). Delegate live API/ecosystem checks to on-demand `research` (or official-doc search fallback).
   - **Subagent & Model Discipline**: Stay inline for small/coupled edits; spawn subagents only for noisy context isolation or independent tracks (parallel writes strictly gated on disjoint file ownership), using intent-based model tiers (`fast/cheap` vs `primary`) defined in `references/slice-contract.md`.
   - **Threshold-Gated Power Tools**: Keep `Standard` setups free of CLI bloat; load `setup/references/power-tools.md` only for opt-in `Power User` setups and apply tools (`ast-outline`, `jq`/`yq`, `rtk`, `rg`/`fd`, `playwright-cli`) only past deterministic break-even thresholds.

---

## 3. Minimum Viable Skill Topology

Cap the package at **4 skills** (enforced by `scripts/validate-skills.py`) to keep always-loaded context minimal across harnesses:

| Skill | Invocation | Responsibility | Disclosed References / Hand-offs |
| :--- | :--- | :--- | :--- |
| `setup` | User-invoked (once) | Detect active harness paths (`agents/openai.yaml` on Codex), offer Standard vs. opt-in Settings/Power-User profile (`~/.config/bob-the-maker/settings.md`, run-verifying CLIs), check & pre-fill companion framework setups (`mattpocock/skills`, `superpowers`, `impeccable`), verify symlinks resolve, sync `AGENTS.md`/`CLAUDE.md` pointers, and scaffold `docs/agents/tech-radar.md` / `docs/adr/` when needed. | `references/settings.md` (opt-in); `references/power-tools.md` (Power User only) |
| `gate` | Model-invoked | Run repo + landscape comparison (`Tool \| Solves \| Audience \| Pros \| Cons/Gap`, skipping web search under Fast Path), ask an upfront Control Dial (`auto` defaults vs. `deep` product-design grill complementing `grill-with-docs`), recommend fitting companion packs, and emit `ABORT`, `PIVOT`, or `BUILD`. | `references/product-design.md` (non-Fast-Path); always hands off `BUILD` to `build` |
| `build` | Model-invoked | Classify `T0`/`T1`/`T2`, consult `tech-radar.md` + live research for current versions, translate intent & route slices across installed companion frameworks, track slices & Important Files (`PLAN.md`/`PROGRESS.md`), run hygiene/hardcode/cleanup + E2E/Ship checks, log extras in `Recommendations`, and loop milestones with `/persona-review` until done. | `references/tech-radar.md`; `references/slice-contract.md` (`T1`/`T2`); `references/frameworks.md` (companion glue); `references/ddia-checklist.md` (`T2` only) |
| `persona-review` | User-invoked | Drive runnable artifacts first, run configurable fresh-context reviews (`2–3` default, `1` quick, or `1–5` via `settings.md`/inline `core`/`balanced`/`broad` spread and `specific`/`exploratory` style; keeping raw code diffs out of non-technical consumer personas), and output `build`-ready `Recommendations`. | Reads running app/CLI/renders (diffs for operator persona only) |

```mermaid
flowchart LR
    U["User Idea / Task"] --> G["gate"]
    G -->|ABORT| X["Stop & Recommend Existing Tool"]
    G -->|"PIVOT (Re-scope)"| G
    G -->|"BUILD / Override"| R["build (T0 / T1 / T2)"]
    R -->|"T0 Spike"| S0["prototype / Direct Slice"]
    R -->|"T1 Monolith (Default)"| S1["tech-radar.md + slice-contract.md -> Deep Seams + tdd + E2E/Ship"]
    R -->|"T2 Data-Intensive"| S2["tech-radar.md + slice-contract.md + ddia-checklist.md + ADRs"]
    S1 --> P["persona-review (Milestone)"]
    S2 --> P
    P -->|Approved QoL Items| R
```

---

## 4. Cross-Harness Portability Contract

- **Discovery Paths** *(verify exact target harness behavior during `setup`)*:
  - Universal / `pi` / Codex: `.agents/skills/` (project) and `~/.agents/skills/` (user)
  - Claude Code: `.claude/skills/` and `~/.claude/skills/`
  - Antigravity (`agy`): `.agents/skills/` (project) and `~/.gemini/config/skills/` (user)
- **Invocation Portability**: Harnesses handle `disable-model-invocation: true` differently (for example, Codex relies on `agents/openai.yaml` metadata); keeping the total at 4 skills keeps baseline context load tiny everywhere.
- **Fresh-Context Isolation**: Express `persona-review` as *"run in isolated fresh context (subagent where supported, or standalone fresh session)"* rather than binding to one harness tool or `pi` extension.
- **Backward-Compatible Upgrades**: New `settings.md` keys must be optional with safe defaults, existing `SKILL.md` commands/flags stay compatible, and `scripts/install.sh --update` must upgrade both symlinked and `--copy` installs without overwriting foreign skills.

---

## 5. Roadmap

1. **Phase 1 (Complete)**: Audit and lock this Master Plan in `PLAN.md`.
2. **Phase 2 (Complete)**: Scaffolded the 4 `SKILL.md` packages (`setup`, `gate`, `build`, `persona-review`), Codex `agents/openai.yaml` metadata, progressive-disclosure references (`tech-radar.md`, `slice-contract.md`, `ddia-checklist.md`, `frameworks.md`, `product-design.md`, `settings.md`, `power-tools.md`), zero-Node installer (`scripts/install.sh` with opt-in companion packs), behavioral regression evals (`evals/promptfooconfig.yaml`), and deterministic CI validation (`scripts/validate-skills.py`).
