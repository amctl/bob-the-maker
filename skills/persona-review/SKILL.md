---
name: persona-review
description: Run on-demand milestone critiques from 2-3 distinct target-user personas (or 1 in quick mode) in isolated contexts.
disable-model-invocation: true
---

# Persona Review

Test the product through fresh eyes grounded in real end-user behavior and goals.

## 1. Drive Target & Pick Personas

When a runnable app, CLI, or endpoint exists, execute or browse the real entry point first — capturing CLI transcripts, HTTP responses, or UI renders/screenshots before spawning reviews.

Pick **2–3 genuinely distinct personas** grounded in the product's actual consumers (for example: *First-Time Non-Technical User*, *Power User on a Deadline*, *Skeptical Operator Maintaining It*). If the user explicitly asks for `quick` mode or names one persona, run **1** focused persona instead. State each persona's specific goal.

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
