---
name: setup
description: Wire Bob the Maker skills, optional user settings, companion frameworks, and harness discovery paths.
disable-model-invocation: true
---

# Setup Bob the Maker

Configure this repository once to work with `gate`, `build`, and `persona-review`.

## 1. Explore

Inspect the workspace before proposing changes:
- `CLAUDE.md` and `AGENTS.md` at the repo root (check for `## Bob the Maker`), `docs/agents/tech-radar.md`, and `docs/adr/`.
- Optional `~/.config/bob-the-maker/settings.md` (and `docs/agents/settings.md`); load [references/settings.md](references/settings.md) only if present or requested.
- Skill discovery for `setup`, `gate`, `build`, and `persona-review` (`SKILL.md` + `agents/openai.yaml` when targeting Codex) and installed companion packs across the active harness.

## 2. Confirm

- **Fast Standard Path (Default)**: If `settings.md` is absent and no advanced options are requested, auto-select present steering file(s) (`CLAUDE.md` and/or `AGENTS.md`; ask only if neither exists), confirm **Standard** wiring in one short line, and mention optional **Advanced** options (`settings.md`, Power-User CLIs, `tech-radar.md`, companion packs) without forcing them.
- **Advanced / Settings Path**: If `settings.md` exists or the user requests advanced setup, ask **one** pre-filled confirmation covering: (1) steering file(s), (2) `settings.md` / Power-User CLIs ([references/power-tools.md](references/power-tools.md)), (3) `docs/agents/tech-radar.md` (only for repo overrides/postmortems), and (4) missing companion installs/setups (`mattpocock/skills`, `superpowers`, `impeccable`).

## 3. Write

After confirmation:
- Update chosen steering file(s) in-place (preserving surrounding edits) with:

```markdown
## Bob the Maker

- Run `gate` on new build pitches before planning or coding.
- Use `build` (`T0`/`T1`/`T2`) for workflow routing and scope lock; log extras under `Recommendations`.
```

- If **Advanced / Settings** was chosen: update `~/.config/bob-the-maker/settings.md` if requested, run-verify Power-User CLIs (`<tool> --version`/`--help` exits `0`) into `### Tooling` per [references/power-tools.md](references/power-tools.md), create `docs/agents/tech-radar.md` if requested, and run approved companion installs/setups.
- **Built-in Self-Check**: Verify `setup`, `gate`, `build`, and `persona-review` `SKILL.md` paths resolve (`test -f` / `find -L`; if a sandbox blocks global symlink targets, verify via file-read directly), summarize companion/fallback status, and run-check any chosen Power-User CLIs.
