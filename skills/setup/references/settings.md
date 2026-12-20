# Optional Settings & Preferences

Load this reference during `/setup` **only** when configuring cross-framework installs, saved user defaults, or Power-User tools (or when `~/.config/bob-the-maker/settings.md` already exists).

## Where Settings Live

- **User-global (optional)**: `~/.config/bob-the-maker/settings.md` — personal defaults across repos (never committed to project git).
- **Repo override (optional)**: `docs/agents/settings.md` — project-specific overrides if team defaults differ.

## Minimal Template (`~/.config/bob-the-maker/settings.md`)

```markdown
# Bob User Settings
profile: standard              # standard | power-user
gate_control: auto             # auto | deep (ask tech/design deep-dive vs defaults)
steering_file: AGENTS.md       # AGENTS.md | CLAUDE.md | both
issue_tracker: github          # github | gitlab | local | other
frameworks:
  - mattpocock/skills          # npx skills@latest add mattpocock/skills
  - pbakaus/impeccable         # npx impeccable install (UI projects)
  # - obra/superpowers         # Claude /plugin install superpowers@superpowers-marketplace
ui_preferences: "clean, utilitarian, high contrast; avoid purple gradients"
stack_preferences: "TypeScript + SQLite/Postgres; minimal dependencies"
persona_count: 2-3             # 1-5 (capped at 5; inline `quick` = 1)
persona_spread: balanced       # core | balanced | broad (distance from target ICP)
persona_style: specific        # specific | exploratory (concrete constraints vs loose)
auto_persona_review: off       # off | quick (auto-run 1-persona check before final handoff)
```

## Pre-Filling & Running Other Setups

1. **Read-first**: If `settings.md` exists, use it to pre-fill `/setup` and companion setup answers (`setup-matt-pocock-skills`, `/impeccable init`, etc.) in **one** confirmation prompt.
2. **Never blind-apply**: Show the exact installs, setup commands, and pre-filled answers before executing or writing files.
3. **Install & initialize**: After confirmation, install missing selected packs, run approved repo setups using the confirmed preferences, and verify `SKILL.md` paths resolve.
4. **Power-User separation**: Only load [power-tools.md](power-tools.md) when `profile: power-user` is selected.
