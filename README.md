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

Pick whichever feels easiest — **no Node/Bun required** for Option A or C:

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

**Project-local or copy-only (no symlinks):**
```bash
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
| **[gate](skills/gate/SKILL.md)** | Automatic before builds | Checks repo + market, pins target user & **product philosophy**, emits `ABORT` / `PIVOT` / `BUILD` | `Fast Path` + `build anyway` override |
| **[build](skills/build/SKILL.md)** | Automatic during coding | Picks `T0`/`T1`/`T2`, reads boring defaults, checks hardcoded config/temp files, loops slices | [tech-radar.md](skills/build/references/tech-radar.md) · [slice-contract.md](skills/build/references/slice-contract.md) |
| **[persona-review](skills/persona-review/SKILL.md)** | `/persona-review` *(or `quick`)* | Runs the real app/CLI first, then critiques from 2–3 isolated user personas *(no code leaks!)* | Outputs `build`-ready `Recommendations` |
| **[setup](skills/setup/SKILL.md)** | `/setup` *(once per repo)* | Syncs `AGENTS.md` / `CLAUDE.md` and configures **Standard** or **Power User** CLI tools | [power-tools.md](skills/setup/references/power-tools.md) |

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
<summary>🛑 Scenario 1: The Commodity Rebuild (<code>ABORT</code>)</summary>

```text
You:   "Build a fast local CLI tool to grep regexes across codebases."
gate:  Checks existing tools -> ABORT.
       "ripgrep (`rg`) already solves this faster and better. Use `rg`."
```

</details>

<details>
<summary>⚡ Scenario 2: The Tiny Bugfix (<code>Fast Path</code>)</summary>

```text
You:   "Fix the off-by-one bug in src/pagination.ts where page 0 passes."
gate:  Fast Path active (skips web market search) -> BUILD (T1).
build: Writes failing test -> fixes validatePage() -> verifies clean diff -> done.
```

</details>

<details>
<summary>🧱 Scenario 3: The Real Product Loop (<code>gate → build → /persona-review</code>)</summary>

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
<summary>🧠 Token & Context Discipline (how Bob cuts cost)</summary>

- **Inline first, subagents only when profitable**: Small edits stay in the main thread; subagents are reserved for noisy discovery (`~1k+` lines) or `3+` disjoint tracks (`fast/cheap` for sweeps, `primary` for architecture).
- **Fresh-chat resets over context rot**: Multi-session `T1`/`T2` work tracks Target User, Product Philosophy, Important Files, and slices in `PLAN.md`/`PROGRESS.md`, cleans temp files, and resets cleanly between major slices.
- **Mechanical budgets**: [scripts/validate-skills.py](scripts/validate-skills.py) enforces `4` skills max, `<= 50` lines per `SKILL.md`, `< 50` lines per reference (`< 100` for `tech-radar.md`), and valid manifests/links.

</details>

<details>
<summary>⚡ Opt-In Power-User CLI Layer (<code>/setup</code> → Power User)</summary>

Standard setups add **zero** CLI config. Opting into **Power User** during `/setup` checks tools by actually running them (`--version` / `--help` exits `0`) and enables only verified tools past break-even thresholds:

- **[rtk](https://github.com/rtk-ai/rtk)** — compresses noisy `git`, `test`, and `build` output
- **[@playwright/cli](https://github.com/microsoft/playwright-cli)** — low-token browser E2E checks & screenshots
- **[@ast-bro/cli](https://github.com/aeroxy/ast-bro)** (`ast-outline` / `ast-bro`) — symbol skeletons on files `>150` lines (`cargo install ast-bro` on Linux)
- **`rg`**, **`fd`**, **`jq`**, **`yq`** — targeted search & config queries (`>50` lines)

</details>

<details>
<summary>📁 Repo Layout & Contributor Checks</summary>

```text
.
├── AGENTS.md                        # Repo steering rules
├── PLAN.md                          # Architecture, operating rules, and portability contract
├── assets/banner.jpg                # README hero illustration
├── skills.sh.json                   # skills.sh directory groupings
├── .claude-plugin/marketplace.json  # Claude Code plugin marketplace manifest
├── evals/                           # Promptfoo behavioral regression suite
├── scripts/
│   ├── install.sh                   # Zero-Node cross-harness installer & self-check
│   ├── validate-skills.py           # CI budget, metadata, manifest, link, and eval validator
│   ├── test_validate_skills.py      # Unit tests for validate-skills.py
│   └── test_install.py              # Integration tests for install.sh
└── skills/                          # setup, gate, build, persona-review (+ references/)
```

```bash
# Run validator + all unit & installer tests (matches GitHub Actions)
python3 scripts/validate-skills.py
python3 -m unittest scripts/test_validate_skills.py scripts/test_install.py -v

# Also verify global harness symlinks, companion skills, and Power-User CLIs
python3 scripts/validate-skills.py --check-global

# Optional live LLM behavioral evals (requires GOOGLE_API_KEY)
bunx promptfoo@latest eval -c evals/promptfooconfig.yaml

# Enable tracked pre-commit hook locally
git config core.hooksPath .githooks
```

</details>

---

[MIT License](LICENSE)
