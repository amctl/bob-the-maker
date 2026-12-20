<p align="center">
  <img src="assets/banner.jpg" alt="Bob the Maker — skeptical product and engineering skill layer" width="760" />
</p>

<h1 align="center">Bob the Maker</h1>

<p align="center">
  <strong>Your coding agent is too polite. Bob teaches it when to say <code>no</code>, when to keep it simple, and how to ship for real humans.</strong>
</p>

<p align="center">
  <a href="https://github.com/amctl/bob-the-maker/actions/workflows/validate.yml"><img src="https://github.com/amctl/bob-the-maker/actions/workflows/validate.yml/badge.svg" alt="Validate Skills" /></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/agentskills.io-compliant-0ea5e9" alt="agentskills.io compliant" /></a>
  <img src="https://img.shields.io/badge/skills-4%20max-f59e0b" alt="4 skills max" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22c55e" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> •
  <a href="#see-it-in-action">See It in Action</a> •
  <a href="#the-4-skills">The 4 Skills</a> •
  <a href="#engineering-tiers">Tiers (T0/T1/T2)</a> •
  <a href="#under-the-hood">Under the Hood</a>
</p>

---

## Why Bob?

Coding agents love saying *"Great idea! Let's build it!"* — even when `ripgrep` already exists, a SQLite monolith would beat microservices, or your CLI crashes on a fresh machine.

| What You Ask | Unchecked Agent | With **Bob the Maker** |
| :--- | :--- | :--- |
| *"Build a fast regex search CLI"* | Writes 600 lines of Python | **`ABORT`** — *"Use `rg`. It already wins."* |
| *"Build an invoice tracker"* | Spins up Redis, Kafka & auth | **`T1` Monolith** — SQLite + 1 runnable slice |
| *"Add `--json` to status"* | Also adds Slack bots & themes | **Scope Lock** — extras logged under `Recommendations` |
| *"Unit tests pass, done?"* | Ships broken first-run UX | **Smoke + `/persona-review`** — real user tries it first |

Works with **Claude Code**, **Codex**, **Antigravity**, and **pi**.

---

## Quick Start

Pick whichever feels easiest — **no Node/Bun required** for the bash installer or telling your agent:

### 1. Zero-Node One-Liner *(macOS, Linux, WSL / Git Bash)*
```bash
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash
```
Auto-detects your installed harnesses (`~/.gemini/config/skills`, `~/.claude/skills`, `~/.agents/skills`), caches Bob in `~/.local/share/bob-the-maker`, protects existing custom skills, and self-checks `SKILL.md`.

### 2. Or Just Tell Your Agent
```text
Install Bob the Maker from https://github.com/amctl/bob-the-maker for my active harness and run /setup.
```

### 3. Activate in Your Project
Open any repo in your coding agent and run:
```text
/setup
```

### 4. Updating Existing Installs
New versions stay backward compatible with existing `AGENTS.md` / `CLAUDE.md` / `settings.md` configs:
```bash
# Zero-Node install (updates both symlinks and --copy installs cleanly)
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash -s -- --update

# Or if installed via npx skills / Claude Code plugin:
npx skills update
# In Claude Code: /plugin update bob-the-maker@bob-the-maker-marketplace
```

<details>
<summary>More install options (npx / bunx, Claude Code plugin, project-local, Windows, manual symlinks)</summary>

**With `npx` or `bunx`:**
```bash
npx skills add amctl/bob-the-maker
# bunx skills add amctl/bob-the-maker

# Optional companion skills (built-in fallbacks work if omitted)
npx skills add mattpocock/skills
```

**Claude Code Plugin Marketplace:**
```text
/plugin marketplace add amctl/bob-the-maker
/plugin install bob-the-maker@bob-the-maker-marketplace
```

**Project-local, companion packs, or copy-only (no symlinks):**
```bash
# Install Bob + default companions (mattpocock, impeccable)
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash -s -- --with-companions

# Or pick specific companions (mattpocock, impeccable, superpowers, all)
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash -s -- --with mattpocock,impeccable,superpowers

# Project-local copy without symlinks
curl -fsSL https://raw.githubusercontent.com/amctl/bob-the-maker/main/scripts/install.sh | bash -s -- --project --copy
```

**Windows (without WSL):** Run Option 1 in **Git Bash**, or use `npx skills add amctl/bob-the-maker` / Option 2 in **PowerShell**.

**Manual symlinks from a local clone:**
```bash
ln -sfn /path/to/bob-the-maker/skills/* ~/.gemini/config/skills/  # Antigravity
ln -sfn /path/to/bob-the-maker/skills/* ~/.claude/skills/         # Claude Code
ln -sfn /path/to/bob-the-maker/skills/* ~/.agents/skills/         # Universal / Codex / pi
```

</details>

---

## The 4 Skills

Bob is hard-capped at **4 skills** (`<= 50` lines each) so it never bloats your agent's context window.

| Skill | Trigger | Superpower | Reference |
| :--- | :--- | :--- | :--- |
| **[gate](skills/gate/SKILL.md)** | Automatic before builds | Compares landscape pros/cons/audience, asks Control Dial (`auto` defaults vs `deep` design grill), recommends packs, emits `spec_locked` | [product-design.md](skills/gate/references/product-design.md) · `Fast Path` + `build anyway` |
| **[build](skills/build/SKILL.md)** | Automatic during coding | Picks `T0`/`T1`/`T2`, routes & translates intent across companion packs, checks diff hygiene, loops slices | [tech-radar.md](skills/build/references/tech-radar.md) · [slice-contract.md](skills/build/references/slice-contract.md) · [frameworks.md](skills/build/references/frameworks.md) |
| **[persona-review](skills/persona-review/SKILL.md)** | `/persona-review` *(e.g. `quick`, `4 broad`)* | Runs the real app/CLI first, then critiques from configurable isolated personas (`1–5`, `core`/`balanced`/`broad`, no code leaks!) | Outputs `build`-ready `Recommendations` |
| **[setup](skills/setup/SKILL.md)** | `/setup` *(once per repo)* | Fast Standard default; optionally pre-fills `~/.config/bob-the-maker/settings.md`, companion packs & CLIs | [settings.md](skills/setup/references/settings.md) · [power-tools.md](skills/setup/references/power-tools.md) |

```mermaid
flowchart LR
    U["Your Idea"] --> G["gate"]
    G -->|"ABORT"| X["Use Existing Tool"]
    G -->|"PIVOT"| G
    G -->|"BUILD / Override"| B["build (T0 / T1 / T2)"]
    B -->|"Verify + Hygiene"| P["/persona-review"]
    P -->|"Approved Slices"| B
```

---

## See It in Action

Click any scenario to see how Bob behaves in a real session:

<details>
<summary>Scenario 1: The Commodity Rebuild (<code>ABORT</code>)</summary>

```text
You:   "Build a fast local CLI tool to grep regexes across codebases."
gate:  Checks existing tools -> ABORT.
       "ripgrep (`rg`) already solves this faster and better. Use `rg`."
```

</details>

<details>
<summary>Scenario 2: The Tiny Bugfix (<code>Fast Path</code>)</summary>

```text
You:   "Fix the off-by-one bug in src/pagination.ts where page 0 passes."
gate:  Fast Path active (skips web market search) -> BUILD (T1).
build: Writes failing test -> fixes validatePage() -> verifies clean diff -> done.
```

</details>

<details>
<summary>Scenario 3: The Real Product Loop (<code>gate → build → /persona-review</code>)</summary>

```text
You:   "Build a local invoice-reminder CLI for solo freelancers."
gate:  Pins Target User + Product Philosophy (<60s value, zero cloud lock-in) -> BUILD (T1)
build: Picks SQLite + single-binary defaults from tech-radar.md, writes tests first,
       verifies clean-start CLI run + no hardcoded secrets, and logs
       "PDF themes + Slack alerts" under Recommendations instead of sneaking them in.
You:   "/persona-review"
agent: Executes the CLI, spawns 3 isolated personas (First-Time Freelancer, Deadline Power User,
       Maintainer), and returns prioritized fixes for your approval.
```

</details>

---

## Engineering Tiers

| Tier | When It Triggers | What Loads | Done Bar |
| :--- | :--- | :--- | :--- |
| **`T0` Spike** | Feasibility or UX question | Minimal runnable slice | Proves or disproves the question fast |
| **`T1` Boring Monolith** | Standard apps & CLIs *(Default)* | [tech-radar.md](skills/build/references/tech-radar.md) + [slice-contract.md](skills/build/references/slice-contract.md) | Tests + diff hygiene + E2E smoke + applicable Ship Readiness |
| **`T2` Data-Intensive** | Proven scale / consistency math | `T1` + [ddia-checklist.md](skills/build/references/ddia-checklist.md) + `docs/adr/` | Fault, idempotency, outbox & rollback checks |

---

## Under the Hood

<details>
<summary>Architecture, Token Budgets &amp; Mechanical CI Enforcement</summary>

Bob follows the 3-stage progressive disclosure model from [agentskills.io](https://agentskills.io) and enforces every budget deterministically in [scripts/validate-skills.py](scripts/validate-skills.py) (see [PLAN.md](PLAN.md) for the authoritative spec):

- **Hard skill & line caps**: Maximum `4` skill directories under `skills/`, `<= 50` lines per `SKILL.md`, `< 50` lines per deep reference (`slice-contract.md`, `ddia-checklist.md`, `frameworks.md`, `product-design.md`, `settings.md`, `power-tools.md`), and `< 100` lines for `tech-radar.md`.
- **Frontmatter & Codex metadata parity**: `name` must match the directory (`^[a-z0-9]+(-[a-z0-9]+)*$`, `<= 64` chars), `description` `1..1024` chars, and every skill's `agents/openai.yaml` must define `interface.display_name`, `interface.short_description` (`25..64` chars), and `policy.allow_implicit_invocation` matching `disable-model-invocation`.
- **Link, symlink & manifest parity**: Verifies relative links across skills, references, `README.md`, and `PLAN.md`; checks `.agents/skills/*` symlinks (and rejects orphan entries); enforces 100% skill parity across [skills.sh.json](skills.sh.json) and [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json); and validates `evals/*.yaml` (`PyYAML` in CI) plus `evals/prompt.js` (`node --check`).
- **Context & subagent discipline**: Main-thread inline execution by default; subagents only for noisy isolation (`~1k+` lines) or `3+` disjoint tracks (`fast/cheap` for discovery/sweeps, `primary` for seams/verdicts); multi-session work tracks `Target User`, `Product Philosophy`, `Important Files`, and slice status in `PLAN.md`/`PROGRESS.md` for clean fresh-chat resets.

</details>

<details>
<summary>Cross-Harness Portability, Isolation &amp; Installer Design</summary>

| Harness | Project Path | User-Global Path | Explicit-Only Control |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy`)** | `.agents/skills/` | `~/.gemini/config/skills/` | `disable-model-invocation: true` |
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` | `disable-model-invocation: true` + marketplace manifest |
| **Codex / `pi`** | `.agents/skills/` | `~/.agents/skills/` | `agents/openai.yaml` (`allow_implicit_invocation: false`) |

- **Installer mechanics ([scripts/install.sh](scripts/install.sh))**: Clones/pulls into `${XDG_DATA_HOME:-$HOME/.local/share}/bob-the-maker`, symlinks (or copies via `--copy` / automatic fallback if symlinks fail), supports opt-in `--with-companions` / `--with <list>`, upgrades both symlinks and Bob copies cleanly via `--update` while refusing to overwrite foreign directories without `--force`, and verifies `SKILL.md` resolves at every target.
- **Persona artifact hygiene ([skills/persona-review/SKILL.md](skills/persona-review/SKILL.md))**: Non-technical consumer personas run in isolated fresh contexts receiving only rendered UI, CLI transcripts, URLs, and user-facing docs (explicitly forbidden from reading source files or raw diffs); source/diffs/config are restricted to the Operator/Maintainer persona.

</details>

<details>
<summary>Opt-In Settings &amp; Companion Framework Glue (<code>settings.md</code> &amp; <code>frameworks.md</code>)</summary>

**Standard** installs keep zero global preference files and zero extra prompt overhead. When you opt into persistent defaults or multi-framework orchestration:

- **Personal defaults ([settings.md](skills/setup/references/settings.md))**: Store optional cross-repo preferences in `~/.config/bob-the-maker/settings.md` (with optional per-repo override in `docs/agents/settings.md`): `profile` (`standard` | `power-user`), `gate_control` (`auto` | `deep`), `steering_file`, `issue_tracker`, `frameworks`, `ui_preferences`, `stack_preferences`, and persona review tuning (`persona_count: 1-5`, `persona_spread: core | balanced | broad`, `persona_style: specific | exploratory`). `/setup` uses these to pre-fill confirmations and companion setups (`/setup-matt-pocock-skills`, `/impeccable init`).
- **Companion routing & intent brief ([frameworks.md](skills/build/references/frameworks.md))**: `build` routes specs/TDD to `mattpocock/skills` or `obra/superpowers` (never mixing both planners on the same slice), UI shaping/polish to `pbakaus/impeccable`, and passes a 4-part Intent-Translation Brief (Target User & JTBD, Product Philosophy & Non-Goals, Locked Tier & Slice Scope, Design & Stack Constraints) so downstream packs don't re-ask settled decisions.

</details>

<details>
<summary>Opt-In Power-User CLI Layer (<code>/setup</code> → Power User)</summary>

**Standard** setups add zero CLI config. Choosing **Power User** in `/setup` probes each tool by executing `--version` / `--help` (never `PATH` existence alone, catching broken `node` shims or missing native binaries) and enables only verified tools past break-even thresholds:

| Tool | Purpose | Break-Even Threshold | Notes |
| :--- | :--- | :--- | :--- |
| `rg` / `fd` | Text & file search | Dirs with `> 15` files | Locate lines first; read targeted ranges |
| `jq` / `yq` | JSON / YAML queries | Configs `> 50` lines | Read small configs directly |
| `ast-outline` / `ast-bro` | Symbol outlines | Source files `> 150` lines | `bun add -g @ast-bro/cli` (`cargo install ast-bro` on Linux) |
| `rtk` | Shell output compression | Broad `git` / `test` / `build` runs | Bypass for raw trace on failing tests |
| `playwright-cli` | Headless browser E2E | Browser UI smoke & screenshots | Shell CLI avoids MCP schema token overhead |

</details>

<details>
<summary>Repo Layout, CI Pipeline &amp; Behavioral Evals</summary>

```text
.
├── AGENTS.md                        # Repo steering rules
├── PLAN.md                          # Architecture, operating rules, and portability contract
├── assets/banner.jpg                # README hero illustration
├── skills.sh.json                   # skills.sh directory groupings
├── .claude-plugin/marketplace.json  # Claude Code plugin marketplace manifest
├── .githooks/pre-commit             # Local pre-commit hook (validator + 18 tests)
├── .github/workflows/validate.yml   # GitHub Actions CI (Python 3.12 + Node 22 + PyYAML)
├── evals/
│   ├── promptfooconfig.yaml         # 15 Promptfoo behavioral regression assertions
│   └── prompt.js                    # Strips frontmatter and injects system/user prompt
├── scripts/
│   ├── install.sh                   # Zero-Node cross-harness installer & self-check
│   ├── validate-skills.py           # Budget, metadata, manifest, link, and eval validator
│   ├── test_validate_skills.py      # 8 unit tests for validate-skills.py
│   └── test_install.py              # 10 integration tests for install.sh
└── skills/                          # setup, gate, build, persona-review (+ references/)
```

```bash
# Run validator + all 18 unit & installer tests (matches GitHub Actions)
python3 scripts/validate-skills.py
python3 -m unittest scripts/test_validate_skills.py scripts/test_install.py -v

# Also verify global harness symlinks, companion skills, and Power-User CLI runnability
python3 scripts/validate-skills.py --check-global

# Run the 15 Promptfoo behavioral evals (requires GOOGLE_API_KEY; override via -p)
bunx promptfoo@latest eval -c evals/promptfooconfig.yaml

# Enable tracked pre-commit hook locally
git config core.hooksPath .githooks
```

</details>

---

[MIT License](LICENSE)
