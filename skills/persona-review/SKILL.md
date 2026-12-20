---
name: persona-review
description: Run on-demand milestone critiques from configurable target-user personas (default 2-3, or 1 in quick mode) in isolated contexts.
disable-model-invocation: true
---

# Persona Review

Test the product through fresh eyes grounded in real end-user behavior and goals.

## 1. Drive Target & Pick Personas

When a runnable app, CLI, or endpoint exists, execute or browse the real entry point first — capturing CLI transcripts, HTTP responses, or UI renders/screenshots before spawning reviews.

Read optional `persona_count` (`1–5`, default `2–3`), `persona_spread` (`core` | `balanced` [default] | `broad`), and `persona_style` (`specific` [default] | `exploratory`) from `~/.config/bob-the-maker/settings.md` (or `docs/agents/settings.md`), overriding inline when asked (e.g., `quick` -> `1`, `/persona-review 4 broad`, or naming a persona):
- **Spread**: `core` stays tightly inside the target user base; `balanced` pairs core users with a first-time/operator view; `broad` adds skeptical/adjacent outsiders.
- **Style**: `specific` gives each persona concrete constraints and a goal; `exploratory` uses looser open-ended perspectives. State each persona's goal.

## 2. Isolate & Sanitize Artifacts

Run each persona in an **isolated fresh context**:
- **Harnesses with subagents**: Launch parallel read-only subagents, one per persona (use `fast/cheap` tier for heavy log/output gathering; `primary` or balanced tier for UX critique).
- **Harnesses without native subagents (e.g., base `pi`)**: Output self-contained, copy-ready review prompts (or run clean headless CLI invocations if permitted) so each persona starts with clean context.

Enforce strict **artifact hygiene**:
- **Consumer / non-technical personas**: Pass only user-facing artifacts (rendered UI/screenshots, CLI transcripts, copy, flows, URLs, or user-facing docs) and explicitly forbid reading source files, tests, diffs, or internal rationale.
- **Operator / Maintainer persona**: Raw diffs, logs, or config are allowed only here.

## 3. Persona Output Contract

Require every persona to stay under **200 words** and answer:
1. **Works well**: What delivered immediate value for your goal?
2. **Friction & broken assumptions**: Where did you get confused, blocked, or hit hardcoded/rigid assumptions?
3. **Scope / QoL proposals**: Concrete improvements or features to cut.

## 4. Aggregate & Hand Off

Present each persona report side by side under its persona heading, preserving every disagreement.

Finish with prioritized `Recommendations` (Impact vs. Effort) formatted as `build`-ready slices (`User -> Action -> Done Check`) so approved items flow straight into the next `build` -> verify -> review cycle. Implement selected items only on explicit user approval.
