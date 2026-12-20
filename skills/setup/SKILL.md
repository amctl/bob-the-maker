---
name: setup
description: Wire Bob the Maker skills, harness discovery paths, and repo-local tech/ADR pointers.
disable-model-invocation: true
---

# Setup Bob the Maker

Configure this repository once to work with `gate`, `build`, and `persona-review`.

## 1. Explore

Inspect the workspace before proposing changes:
- `CLAUDE.md` and `AGENTS.md` at the repo root (check for an existing `## Bob the Maker` section).
- `docs/agents/tech-radar.md` and `docs/adr/`.
- Installed companion skills (`grilling`, `prototype`, `research`, `to-spec`, `implement`, `tdd`, `codebase-design`, `domain-modeling`, `code-review`, `handoff`) across the active harness global dir (`~/.gemini/config/skills/`, `~/.claude/skills/`, or `~/.agents/skills/`) and any present `.agents/skills/` or `.claude/skills/`.
- Skill discovery for `setup`, `gate`, `build`, and `persona-review` in the active harness (including `agents/openai.yaml` when targeting Codex); only check other harnesses if already present or requested.

## 2. Confirm

Summarize what is present, missing, or unlinked, then ask one concise confirmation (unless the user already specified all choices upfront) covering:
1. **Steering file**: Update all present steering files (`CLAUDE.md` and/or `AGENTS.md`) to prevent drift; if neither exists, ask which one(s) to create.
2. **Profile**: **Standard (Default)** (zero extra CLI config/tokens) or **Power User** (load [references/power-tools.md](references/power-tools.md), run-verify agent CLIs like `rg`, `fd`, `jq`/`yq`, `ast-outline`, `rtk`, `playwright-cli`, and add `### Tooling` for runnable tools only).
3. **Repo-local tech overrides**: Create `docs/agents/tech-radar.md` only if this repo uses custom stack defaults or has rejected-tech postmortems to preserve; create `docs/adr/` lazily when the first ADR lands.
4. **Companion skills & harness wiring**: If companion skills are missing, propose `npx`/`bunx skills add mattpocock/skills` (or `git clone` fallback; standalone fallbacks still work). Propose any needed active-harness symlinks and verify `SKILL.md` + `agents/openai.yaml` metadata resolve.

## 3. Write

After confirmation:
- Update the chosen steering file(s) in-place (preserving surrounding edits) with:

```markdown
## Bob the Maker

- Run `gate` on new build pitches before planning or coding.
- Use `build` (`T0`/`T1`/`T2`) for workflow routing and scope lock; log extras under `Recommendations`.
```

- If **Power User** was chosen, install/verify requested CLIs by running `<tool> --version` (or `--help`), and append only runnable tools (`exit 0`) under `### Tooling` per [references/power-tools.md](references/power-tools.md).
- If requested, create `docs/agents/tech-radar.md` with only repo-specific overrides (`Axis | Choice | Rationale`) and rejected-tech notes (`Tech | Rejected Because`), keeping general stack defaults out of the repo.
- If approved, install missing companion skills (`npx`/`bunx skills add mattpocock/skills`, or `git clone` + symlink if Node/Bun are absent) and create any requested harness wiring/symlinks.
- **Built-in Self-Check**: Verify `setup`, `gate`, `build`, and `persona-review` `SKILL.md` paths resolve (following symlinks via `test -f` / `find -L`), summarize companion/fallback status, and run-check any chosen Power-User CLIs (`--version`/`--help` exits `0`, never `PATH` existence alone).
