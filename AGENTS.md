# Agent Instructions

- Architecture & scope rules: see [PLAN.md](PLAN.md).
- Validate skills before committing: `python3 scripts/validate-skills.py`.
- Keep upgrades backward compatible (`install.sh --update`, optional `settings.md` defaults) and run tests before releasing.

## Bob the Maker

- Run `gate` on new build pitches before planning or coding.
- Use `build` (`T0`/`T1`/`T2`) for workflow routing and scope lock; log extras under `Recommendations`.

### Tooling (Threshold-Gated)
- Search/config: use `rg`/`fd` to locate lines before targeted reads (skip re-reads); `jq`/`yq` only >50 lines.
- Verification: use `rtk` on broad test/git runs (raw output if a failure trace truncates).
