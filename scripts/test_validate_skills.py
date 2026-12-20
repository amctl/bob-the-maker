#!/usr/bin/env python3
"""Unit tests for scripts/validate-skills.py."""

from __future__ import annotations

import importlib.util
import json
import pathlib
import shutil
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("validate_skills", ROOT / "scripts" / "validate-skills.py")
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class ValidateSkillsTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self._tmp.name) / "repo"
        shutil.copytree(ROOT, self.repo, symlinks=True, ignore=shutil.ignore_patterns(".git"))
        self._orig = (MOD.ROOT, MOD.SKILLS_DIR, MOD.LINK_DIR, MOD.GLOBAL_SKILL_DIRS)
        MOD.ROOT = self.repo
        MOD.SKILLS_DIR = self.repo / "skills"
        MOD.LINK_DIR = self.repo / ".agents" / "skills"

    def tearDown(self) -> None:
        MOD.ROOT, MOD.SKILLS_DIR, MOD.LINK_DIR, MOD.GLOBAL_SKILL_DIRS = self._orig
        self._tmp.cleanup()

    def test_clean_repo_passes(self) -> None:
        self.assertEqual(MOD.validate(), [])

    def test_orphan_symlink_rejected(self) -> None:
        (self.repo / ".agents" / "skills" / "ghost").symlink_to("../../skills/ghost")
        errs = MOD.validate()
        self.assertTrue(any("ghost: orphan entry" in e for e in errs), errs)

    def test_manifest_parity_checked(self) -> None:
        sh = self.repo / "skills.sh.json"
        sh_data = json.loads(sh.read_text(encoding="utf-8"))
        sh_data["groupings"][0]["skills"].remove("gate")
        sh.write_text(json.dumps(sh_data), encoding="utf-8")
        errs = MOD.validate()
        self.assertTrue(any("skills.sh.json: missing skills gate" in e for e in errs), errs)

        mp = self.repo / ".claude-plugin" / "marketplace.json"
        mp_data = json.loads(mp.read_text(encoding="utf-8"))
        mp_data["plugins"][0]["skills"].remove("./skills/setup")
        mp.write_text(json.dumps(mp_data), encoding="utf-8")
        errs = MOD.validate()
        self.assertTrue(any("marketplace.json: missing skills setup" in e for e in errs), errs)

    def test_crlf_and_malformed_frontmatter(self) -> None:
        gate_md = self.repo / "skills" / "gate" / "SKILL.md"
        gate_md.write_bytes(gate_md.read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(MOD.validate(), [])

        gate_md.write_text("---\nname: gate\n  nested: bad\n---\n# Gate\n", encoding="utf-8")
        errs = MOD.validate()
        self.assertTrue(any("unsupported frontmatter line" in e for e in errs), errs)

    def test_openai_yaml_sections(self) -> None:
        oy = self.repo / "skills" / "gate" / "agents" / "openai.yaml"
        oy.write_text(
            'display_name: "Bob Gate"\nshort_description: "Stress-test ideas and build-vs-buy before code"\nallow_implicit_invocation: true\n',
            encoding="utf-8",
        )
        errs = MOD.validate()
        self.assertTrue(any("missing interface.display_name" in e for e in errs), errs)

        parsed = MOD.parse_openai_yaml('interface:\n  display_name: "X"\ntop_key: true\n')
        self.assertIn("top_key", parsed)
        self.assertNotIn("interface.top_key", parsed)

    def test_evals_checked(self) -> None:
        pjs = self.repo / "evals" / "prompt.js"
        pjs.write_text("function foo() {}\n", encoding="utf-8")
        errs = MOD.validate()
        self.assertTrue(any("evals/prompt.js: missing module.exports" in e for e in errs), errs)

        if MOD._yaml is not None:
            cfg = self.repo / "evals" / "promptfooconfig.yaml"
            cfg.write_text("prompts:\n  - [unclosed\n", encoding="utf-8")
            errs = MOD.validate()
            self.assertTrue(any("invalid YAML" in e for e in errs), errs)

    def test_check_global_probes_clis_without_global_dirs(self) -> None:
        MOD.GLOBAL_SKILL_DIRS = (self.repo / "nonexistent-global-skills",)
        errs, notes = MOD.check_global()
        self.assertEqual(errs, [])
        self.assertTrue(any("No user-global skill dirs found" in n for n in notes), notes)
        self.assertTrue(any("Power-user CLI (rg):" in n for n in notes), notes)

    def test_reference_line_budgets_and_broken_links_checked(self) -> None:
        settings_ref = self.repo / "skills" / "setup" / "references" / "settings.md"
        settings_ref.unlink()
        errs = MOD.validate()
        self.assertTrue(any("broken relative link 'references/settings.md'" in e for e in errs), errs)

        settings_ref.write_text("# Settings\n" + ("line\n" * 50), encoding="utf-8")
        errs = MOD.validate()
        self.assertTrue(any("settings.md:" in e and "exceeds <50 line budget" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
