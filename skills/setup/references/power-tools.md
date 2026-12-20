# Power-User CLI Layer (Opt-In)

Load this reference during `/setup` **only** when the user selects the **Power User** profile.

## Agent Token-Saving CLIs (Skip Human Pretty-Printers)

Skip formatting-only tools (`bat`, `eza`, `delta`) that add ANSI/layout noise. Check only CLIs that reduce tokens or speed up discovery:

| Need | Prefer | Over | Install Hint (if missing) |
| :--- | :--- | :--- | :--- |
| Text search | `rg` | `grep` | OS package manager (`ripgrep`) |
| File search | `fd` | `find` | OS package manager (`fd`) |
| JSON / YAML query | `jq` / `yq` | full-file read | OS package manager (`jq`, `yq`) |
| Symbol outlines | `ast-outline` / `ast-bro` | full-file read | `bun add -g @ast-bro/cli` (or `npm`) |
| Shell compression | `rtk` | raw CLI spam | `curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh \| sh && rtk init --global` |
| Browser E2E | `playwright-cli` | `@playwright/mcp` | `bun add -g @playwright/cli@latest` (or `npm`) |

## Break-Even Thresholds (Only Use When It Saves Tokens)

Apply optimizations **only** past break-even; skip them on small files/tasks to avoid tool-call overhead or lossy re-runs:
- **`ast-outline` / `ast-bro`**: only on files `> ~150` lines or unfamiliar modules (read smaller files directly).
- **`jq` / `yq`**: only on JSON/YAML `> ~50` lines (read small configs directly).
- **`rg` / `fd`**: locate exact lines first on non-trivial dirs (`> 15` files), then read targeted line ranges without re-reading unchanged lines.
- **`rtk` / quiet flags**: default for broad `git`/`test`/`build` runs; bypass for raw output only on the specific failing test when a trace is truncated.
- **Subagents (`fast/cheap`)**: only when search/log noise exceeds ~1k lines or 3+ disjoint tracks; stay inline otherwise.

## Writing the Steering Pointer

Write **only** the tools verified on `PATH` (never list uninstalled tools) as a compact block under `## Bob the Maker` in `AGENTS.md` / `CLAUDE.md`:

```markdown
### Tooling (Threshold-Gated)
- Use `rg`/`fd` to locate lines before targeted reads (skip re-reads); use `ast-outline` only >150 lines and `jq`/`yq` only >50 lines.
- Use `rtk` on broad test/git runs (raw output only if a failure trace is truncated); prefer `playwright-cli` for browser E2E.
```
Omit any tool from that block that is not installed on `PATH`.
