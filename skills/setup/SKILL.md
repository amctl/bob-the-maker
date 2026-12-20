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
- Installed companion skills (`grilling`, `prototype`, `research`, `to-spec`, `implement`, `tdd`, `codebase-design`, `domain-modeling`, `code-review`, `handoff`) across `.agents/skills/`, `.claude/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, and `~/.gemini/config/skills/`.
- Skill discovery for `setup`, `gate`, `build`, and `persona-review` in the active harness (including `agents/openai.yaml` explicit-invocation metadata when targeting Codex).

## 2. Confirm

Summarize what is present, missing, or unlinked, then ask one concise confirmation covering:
1. **Steering file**: Update `CLAUDE.md` if present, else `AGENTS.md` if present; if neither exists, ask which one to create.
2. **Profile**: **Standard (Default)** (zero extra CLI config/tokens) or **Power User** (load [references/power-tools.md](references/power-tools.md), check/install agent CLIs like `rg`, `fd`, `jq`/`yq`, `ast-outline`, `rtk`, `playwright-cli`, and add a compact `### Tooling` block for verified tools only).
3. **Repo-local tech overrides**: Create `docs/agents/tech-radar.md` only if this repo uses custom stack defaults or has rejected-tech postmortems to preserve; create `docs/adr/` lazily when the first ADR lands.
4. **Companion skills & harness wiring**: If companion skills are missing, propose `npx`/`bunx skills add mattpocock/skills` (standalone fallbacks still work). Propose any needed harness symlinks or `agents/openai.yaml` wiring, and verify symlinks resolve (`SKILL.md` exists at target).

## 3. Write

After confirmation:
- Update the chosen steering file in-place (preserving surrounding edits) with:

```markdown
## Bob the Maker

- Run `gate` on new build pitches before planning or coding.
- Use `build` (`T0`/`T1`/`T2`) for workflow routing and scope lock; log extras under `Recommendations`.
```

- If **Power User** was chosen, install/verify requested CLIs and append only verified tools under `### Tooling` per [references/power-tools.md](references/power-tools.md).
- If requested, create `docs/agents/tech-radar.md` with only repo-specific overrides (`Axis | Choice | Rationale`) and rejected-tech notes (`Tech | Rejected Because`), keeping general stack defaults out of the repo.
- If approved, install missing companion skills (`npx skills add mattpocock/skills` or `bunx skills add mattpocock/skills`) and create any requested harness wiring/symlinks.
- **Built-in Self-Check**: Verify `setup`, `gate`, `build`, and `persona-review` `SKILL.md` paths resolve (including symlinks), summarize companion/fallback status, and verify any chosen Power-User CLIs on `PATH` (no external validator script required).
