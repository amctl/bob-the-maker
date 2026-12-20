#!/usr/bin/env python3
"""Validate agentskills.io frontmatter, Codex metadata, links, and local symlinks."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
LINK_DIR = ROOT / ".agents" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
COMPANION_SKILLS = (
    "grilling",
    "prototype",
    "research",
    "to-spec",
    "implement",
    "tdd",
    "codebase-design",
    "domain-modeling",
    "code-review",
    "handoff",
)
GLOBAL_SKILL_DIRS = (
    pathlib.Path.home() / ".gemini" / "config" / "skills",
    pathlib.Path.home() / ".claude" / "skills",
    pathlib.Path.home() / ".agents" / "skills",
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data, match.group(2)


def parse_openai_yaml(text: str) -> dict[str, str]:
    data: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.endswith(":"):
            continue
        if ":" in stripped:
            k, v = stripped.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def check_relative_links(md_path: pathlib.Path, base_dir: pathlib.Path, text: str, errors: list[str]) -> None:
    """Validate relative markdown links in a file, ignoring external URLs and #anchors."""
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:", "file://", "#")):
            continue
        rel_target = target.split("#", 1)[0]
        if rel_target and not (base_dir / rel_target).exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken relative link {target!r}")


def validate() -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        return ["no skill directories found under skills/"]
    if len(skill_dirs) > 4:
        errors.append(f"found {len(skill_dirs)} skills; cap is 4")

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill_dir.name}: missing SKILL.md")
            continue

        skill_text = skill_md.read_text(encoding="utf-8")
        skill_lines = len(skill_text.splitlines())
        if skill_lines > 50:
            errors.append(f"{skill_md.relative_to(ROOT)}: {skill_lines} lines exceeds <=50 line budget")

        try:
            fm, body = parse_frontmatter(skill_text)
        except ValueError as exc:
            errors.append(f"{skill_md.relative_to(ROOT)}: {exc}")
            continue

        name = fm.get("name", "")
        desc = fm.get("description", "")
        disabled = fm.get("disable-model-invocation", "").lower() == "true"

        if name != skill_dir.name:
            errors.append(f"{skill_md.relative_to(ROOT)}: name {name!r} != folder {skill_dir.name!r}")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill_md.relative_to(ROOT)}: invalid name {name!r}")
        if not desc or len(desc) > 1024:
            errors.append(f"{skill_md.relative_to(ROOT)}: description must be 1..1024 chars")

        check_relative_links(skill_md, skill_dir, body, errors)

        openai_yaml = skill_dir / "agents" / "openai.yaml"
        if not openai_yaml.exists():
            errors.append(f"{skill_dir.name}: missing agents/openai.yaml")
        else:
            meta = parse_openai_yaml(openai_yaml.read_text(encoding="utf-8"))
            short_desc = meta.get("short_description", "")
            allow_implicit = meta.get("allow_implicit_invocation", "").lower()
            if not meta.get("display_name"):
                errors.append(f"{openai_yaml.relative_to(ROOT)}: missing display_name")
            if not (25 <= len(short_desc) <= 64):
                errors.append(
                    f"{openai_yaml.relative_to(ROOT)}: short_description must be 25..64 chars (got {len(short_desc)})"
                )
            expected_implicit = "false" if disabled else "true"
            if allow_implicit != expected_implicit:
                errors.append(
                    f"{openai_yaml.relative_to(ROOT)}: allow_implicit_invocation={allow_implicit!r} != {expected_implicit!r}"
                )

        link_path = LINK_DIR / skill_dir.name
        if not link_path.is_symlink() or link_path.resolve() != skill_dir.resolve():
            errors.append(f"{link_path.relative_to(ROOT)}: missing or broken symlink to {skill_dir.relative_to(ROOT)}")

    required_refs = {
        SKILLS_DIR / "build" / "references" / "tech-radar.md",
        SKILLS_DIR / "build" / "references" / "slice-contract.md",
        SKILLS_DIR / "build" / "references" / "ddia-checklist.md",
        SKILLS_DIR / "setup" / "references" / "power-tools.md",
    }
    discovered_refs = set(SKILLS_DIR.glob("*/references/*.md"))
    for missing_ref in sorted(required_refs - discovered_refs):
        errors.append(f"{missing_ref.relative_to(ROOT)}: missing")

    for ref_path in sorted(discovered_refs):
        ref_text = ref_path.read_text(encoding="utf-8")
        limit = 100 if ref_path.name == "tech-radar.md" else 50
        line_count = len(ref_text.splitlines())
        if line_count >= limit:
            errors.append(f"{ref_path.relative_to(ROOT)}: {line_count} lines exceeds <{limit} line budget")
        check_relative_links(ref_path, ref_path.parent, ref_text, errors)

    for doc_path in (ROOT / "README.md", ROOT / "PLAN.md"):
        if doc_path.exists():
            check_relative_links(doc_path, ROOT, doc_path.read_text(encoding="utf-8"), errors)

    evals_dir = ROOT / "evals"
    if evals_dir.exists():
        for eval_cfg in sorted(evals_dir.glob("*.yaml")):
            cfg_text = eval_cfg.read_text(encoding="utf-8")
            for target in re.findall(r"file://([^\s\"']+)", cfg_text):
                if not (evals_dir / target).exists():
                    errors.append(f"{eval_cfg.relative_to(ROOT)}: broken file:// target {target!r}")

    skills_sh = ROOT / "skills.sh.json"
    if skills_sh.exists():
        try:
            sh_data = json.loads(skills_sh.read_text(encoding="utf-8"))
            for group in sh_data.get("groupings", []):
                for skill_name in group.get("skills", []):
                    if not (SKILLS_DIR / skill_name / "SKILL.md").is_file():
                        errors.append(f"skills.sh.json: unknown skill {skill_name!r}")
        except json.JSONDecodeError as exc:
            errors.append(f"skills.sh.json: invalid JSON ({exc})")

    marketplace = ROOT / ".claude-plugin" / "marketplace.json"
    if marketplace.exists():
        try:
            mp_data = json.loads(marketplace.read_text(encoding="utf-8"))
            for plugin in mp_data.get("plugins", []):
                for skill_rel in plugin.get("skills", []):
                    if not (ROOT / skill_rel / "SKILL.md").is_file():
                        errors.append(f".claude-plugin/marketplace.json: missing SKILL.md at {skill_rel!r}")
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/marketplace.json: invalid JSON ({exc})")

    return errors


def check_global() -> tuple[list[str], list[str]]:
    """Inspect user-global harness skill dirs for broken symlinks and companion skills."""
    errors: list[str] = []
    notes: list[str] = []
    bob_skills = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    installed_companions: set[str] = set()

    existing_dirs = [d for d in GLOBAL_SKILL_DIRS if d.exists()]
    if not existing_dirs:
        notes.append("No user-global skill dirs found (~/.gemini/config/skills, ~/.claude/skills, ~/.agents/skills).")
        return errors, notes

    for gdir in existing_dirs:
        for entry in sorted(gdir.iterdir()):
            if entry.is_symlink() and not entry.exists():
                errors.append(f"{entry}: broken symlink -> {entry.readlink()}")

        linked = [name for name in bob_skills if (gdir / name / "SKILL.md").is_file()]
        notes.append(f"{gdir}: Bob skills wired ({len(linked)}/{len(bob_skills)}): {', '.join(linked) or 'none'}")
        for comp in COMPANION_SKILLS:
            if (gdir / comp / "SKILL.md").is_file():
                installed_companions.add(comp)

    missing = [comp for comp in COMPANION_SKILLS if comp not in installed_companions]
    notes.append(
        f"Companion skills: {len(installed_companions)}/{len(COMPANION_SKILLS)} installed"
        + (f" (missing: {', '.join(missing)})" if missing else " (all present)")
    )
    for tool_name, hint in (
        ("rg", "power-user text search: ripgrep"),
        ("fd", "power-user file search: fd"),
        ("jq", "power-user JSON query: jq"),
        ("yq", "power-user YAML query: yq"),
        ("ast-outline", "power-user symbol outlines: @ast-bro/cli"),
        ("rtk", "power-user shell compression: rtk-ai/rtk"),
        ("playwright-cli", "power-user browser E2E: @playwright/cli"),
    ):
        tool_path = shutil.which(tool_name)
        notes.append(
            f"Power-user CLI ({tool_name}): {tool_path}"
            if tool_path
            else f"Power-user CLI ({tool_name}): not found ({hint})"
        )
    return errors, notes


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Bob the Maker skills and optional global harness wiring.")
    parser.add_argument(
        "--check-global",
        action="store_true",
        help="Also verify user-global harness symlinks and installed companion skills.",
    )
    args = parser.parse_args()

    errors = validate()
    notes: list[str] = []
    if args.check_global:
        global_errors, notes = check_global()
        errors.extend(global_errors)

    for note in notes:
        print(f"INFO: {note}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    skill_count = sum(1 for p in SKILLS_DIR.iterdir() if p.is_dir())
    print(f"PASS: validated {skill_count} skills, Codex metadata, links, and symlinks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
