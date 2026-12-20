# Bob the Maker

[![Validate Skills](https://github.com/amctl/bob-the-maker/actions/workflows/validate.yml/badge.svg)](https://github.com/amctl/bob-the-maker/actions/workflows/validate.yml)

A lean, skeptical product and engineering skill layer for AI coding agents (`Claude Code`, `Codex`, `Antigravity`, and `pi`), compliant with the [agentskills.io](https://agentskills.io) specification.

Coding agents are eager to say yes. Left unchecked, they will build software that already exists as a mature tool, over-engineer simple apps, add features you didn't ask for, and stop after unit tests pass without checking whether a real user can actually run or understand the product.

**Bob the Maker** adds a compact 4-skill discipline layer on top of your existing agent harness—without heavy planning ceremonies or prompt bloat.

---

## How It Works

```mermaid
flowchart LR
    U["Your Idea or Task"] --> G["gate"]
    G -->|"ABORT"| X["Stop & Use Existing Tool"]
    G -->|"PIVOT"| G
    G -->|"BUILD / Override"| B["build (T0 / T1 / T2)"]
    B -->|"T0 Spike"| S0["Throwaway Slice"]
    B -->|"T1 Monolith (Default)"| S1["Slice Contract + E2E Smoke + Ship Check"]
    B -->|"T2 Data-Intensive"| S2["DDIA Checklist + ADRs"]
    S1 --> P["/persona-review"]
    S2 --> P
    P -->|"Approved Slices"| B
```

1. **[gate](skills/gate/SKILL.md)** *(automatic before new builds)*: Checks your repo and existing open-source/SaaS tools first, pins the target user and **product philosophy**, challenges cold-start friction (`<60s` first-time user value) in at most 2 rounds, and emits `ABORT`, `PIVOT`, or `BUILD`. Includes a **Fast Path** that skips web market searches for small in-repo fixes, plus an immediate `build anyway` / `T0 Spike` override.
2. **[build](skills/build/SKILL.md)** *(automatic during implementation)*: Classifies the task into `T0`, `T1`, or `T2`, picks boring defaults from [tech-radar.md](skills/build/references/tech-radar.md) (researching current package/API versions when needed), logs unrequested extras under `Recommendations` instead of sneaking them into your diff, checks for hardcoded values/temp files, verifies a **Consumer E2E Smoke Check** and applicable **Ship Readiness** checks, and loops milestones with `/persona-review` until finalized.
3. **[persona-review](skills/persona-review/SKILL.md)** *(user-invoked via `/persona-review`)*: Drives the runnable app/CLI first, then launches 2–3 isolated fresh-context reviews from distinct user perspectives (or 1 in explicit quick mode). Non-technical consumer personas see only rendered UI/CLI flows or user-facing docs—never raw code diffs—so they critique the actual product experience.
4. **[setup](skills/setup/SKILL.md)** *(user-invoked once via `/setup`)*: Wires steering rules (`AGENTS.md` or `CLAUDE.md`), checks companion skills and symlinks, and lets you choose between **Standard** (zero extra CLI config) or **Power User** (opt-in threshold-gated tools).

### What a Session Looks Like

```text
You:   "Build a fast local CLI tool to grep regexes across codebases."
gate:  "ABORT — ripgrep (`rg`) already solves this better. Use `rg`."

You:   "Okay, build a local invoice-reminder CLI for solo freelancers."
gate:  Checks cold-start (<60s value), locks target user + done check -> BUILD (T1)
build: Picks SQLite + single-binary defaults from tech-radar.md, ships one E2E slice,
       verifies clean-start CLI run, and logs "PDF themes + Slack alerts" under Recommendations.
You:   "/persona-review"
agent: Runs the CLI, then spawns 3 isolated user personas (First-Time Freelancer,
       Deadline Power User, Maintainer) and returns build-ready fixes to approve.
```

---

## Engineering Tiers & Technical Design

Bob enforces token economy mechanically via [scripts/validate-skills.py](scripts/validate-skills.py): **4 skills max**, `<= 50` lines per `SKILL.md`, and progressive disclosure so references load only when triggered.

### Calibrated Tiers (`T0` / `T1` / `T2`)
| Tier | When to Use | What Loads | Verification Bar |
| :--- | :--- | :--- | :--- |
| **`T0` Spike** | Settle a feasibility or UX question fast | Minimal inline slice (`prototype` if installed) | Smallest runnable path proves/disproves the question |
| **`T1` Boring Monolith** *(Default)* | Standard apps & CLIs (`0–10k` users) | [tech-radar.md](skills/build/references/tech-radar.md) + [slice-contract.md](skills/build/references/slice-contract.md) | Unit/seam tests + diff hygiene (no hardcoded config/temp files) + Consumer E2E Smoke Check + applicable Ship Readiness (`.env.example`, seed, README command, health check) |
| **`T2` Data-Intensive** | Verified high throughput, replication, or strict consistency needs | `T1` + [ddia-checklist.md](skills/build/references/ddia-checklist.md) + `docs/adr/` | Fault, idempotency, outbox, and rollback verification |

### Token & Context Discipline
- **Inline first, subagents only when they pay off**: Small and coupled edits stay in the main thread so you don't pay subagent startup overhead. Subagents are reserved for noisy context isolation or truly independent tracks—parallel writes require strictly disjoint file ownership, using intent-based tiers (`fast/cheap` for discovery/sweeps vs. `primary` for architecture/integration).
- **Proactive fresh-chat resets**: On multi-session `T1`/`T2` projects, [slice-contract.md](skills/build/references/slice-contract.md) tracks slices in one `PLAN.md`/`PROGRESS.md` file and resets to a fresh chat between major slices (`handoff` if installed) instead of waiting for context rot and lossy mid-task compaction.
- **Threshold-gated Power-User CLIs**: Choosing **Power User** in `/setup` loads [power-tools.md](skills/setup/references/power-tools.md) and enables tools *only past break-even* (`ast-outline`/`ast-bro` only `>150` lines, `jq`/`yq` only `>50` lines, `rg`/`fd` before targeted line reads, `rtk` for noisy terminal output, `@playwright/cli` for low-token browser E2E). Normal users pay zero extra tokens.

---

## Installation

*(Note: the GitHub repository is `amctl/bob-the-maker`, regardless of your local directory name.)*

### Quick Start (Humans & Agents)

**Option A — Zero-Node one-liner (macOS, Linux, WSL / Git Bash):**
```bash
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash
# Project-local install (.agents/skills/) or copy without symlinks:
# curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash -s -- --project --copy
```
Auto-detects installed harnesses (`~/.gemini/config/skills`, `~/.claude/skills`, `~/.agents/skills`), caches the repo under `~/.local/share/bob-the-maker`, refuses to overwrite foreign skill folders without `--force`, and verifies `SKILL.md` resolves. *(On Windows without WSL, run Option A in Git Bash, or use Option B/C in PowerShell.)*

**Option B — With `npx` or `bunx`:**
```bash
npx skills add amctl/bob-the-maker
# bunx skills add amctl/bob-the-maker

# Optional: recommended companion skills (built-in fallbacks work if omitted)
npx skills add mattpocock/skills
# bunx skills add mattpocock/skills
```

**Option C — Tell your agent directly:**
```text
Install Bob the Maker from https://github.com/amctl/bob-the-maker for my active harness and run /setup.
```

Or install from a local clone:
```bash
npx skills add .
# bunx skills add .
```

### Claude Code Plugin Marketplace
```text
/plugin marketplace add amctl/bob-the-maker
/plugin install bob-the-maker@bob-the-maker-marketplace
```

### Manual Symlinks & Harness Paths
- **Universal / `pi` / Codex / Antigravity (project-level)**: `.agents/skills/` (already wired in this repo, with Codex `agents/openai.yaml` metadata in each skill).
- **Antigravity (user-global)**: use absolute repo paths so symlinks resolve cleanly:
  ```bash
  ln -sfn /path/to/bob-the-maker/skills/* ~/.gemini/config/skills/
  ```
- **Claude Code (user-global)**:
  ```bash
  ln -sfn /path/to/bob-the-maker/skills/* ~/.claude/skills/
  ```

### Verify Your Install
Open your project in your coding agent and run:
```text
/setup
```
`/setup` includes a built-in self-check that verifies skill discovery, symlinks, companion skills, and any Power-User CLIs you choose—no external script needed in your target repo.

---

## Optional Power-User Tooling

If you opt into the **Power User** profile during `/setup`, these tools cut token burn when paired with Bob's break-even rules:
- **[rtk](https://github.com/rtk-ai/rtk)** — compresses noisy `git`, `test`, and `build` terminal outputs (`rtk init --global`).
- **[@playwright/cli](https://github.com/microsoft/playwright-cli)** — shell-based browser E2E checks & screenshots without MCP schema bloat.
- **[@ast-bro/cli](https://github.com/aeroxy/ast-bro)** (`ast-outline` / `ast-bro`) — symbol skeletons for large files (`>150` lines).
- **`rg`**, **`fd`**, **`jq`**, **`yq`** — fast targeted search and structured config queries.

---

## Repo Layout

```text
.
├── AGENTS.md                        # Repo steering rules
├── PLAN.md                          # Architecture, operating rules, and portability contract
├── skills.sh.json                   # skills.sh directory groupings
├── .claude-plugin/marketplace.json  # Claude Code plugin marketplace manifest
├── evals/                           # Promptfoo behavioral regression suite
├── scripts/
│   ├── install.sh                   # Zero-Node cross-harness installer & self-check
│   ├── validate-skills.py           # CI budget, metadata, manifest, link, and eval validator
│   ├── test_validate_skills.py      # Unit tests for validate-skills.py
│   └── test_install.py              # Integration tests for install.sh
└── skills/
    ├── setup/                       # /setup skill + references/power-tools.md
    ├── gate/                        # Pre-build adversarial gate + Fast Path
    ├── build/                       # T0/T1/T2 router + tech-radar, slice-contract, ddia-checklist
    └── persona-review/              # /persona-review isolated UX critique
```

---

## Repo Contributor Checks & CI

Every push and pull request runs [validate.yml](.github/workflows/validate.yml):

```bash
# Validate skill budgets, frontmatter, Codex metadata, links, symlinks, and eval paths
python3 scripts/validate-skills.py
python3 -m unittest scripts/test_validate_skills.py scripts/test_install.py -v

# Also inspect user-global harness symlinks, companion skills, and Power-User CLIs
python3 scripts/validate-skills.py --check-global

# Optional behavioral regression evals (requires GOOGLE_API_KEY; override provider via -p)
bunx promptfoo@latest eval -c evals/promptfooconfig.yaml
# npx promptfoo@latest eval -c evals/promptfooconfig.yaml -p openai:gpt-5-mini

# Enable the tracked pre-commit hook locally
git config core.hooksPath .githooks
```

## License

[MIT](LICENSE)
