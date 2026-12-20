#!/usr/bin/env python3
"""Integration tests for scripts/install.sh."""

from __future__ import annotations

import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
INSTALL_SH = ROOT / "scripts" / "install.sh"
SKILLS = ("setup", "gate", "build", "persona-review")


class InstallScriptTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = pathlib.Path(self._tmp.name)
        self.home = self.base / "home"
        self.home.mkdir()
        self.project = self.base / "project"
        self.project.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_install(self, *args: str, cwd: pathlib.Path | None = None, env_extra: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["HOME"] = str(self.home)
        env["XDG_DATA_HOME"] = str(self.home / ".local" / "share")
        if env_extra:
            env.update(env_extra)
        bash_bin = shutil.which("bash") or "/bin/bash"
        return subprocess.run(
            [bash_bin, str(INSTALL_SH), *args],
            cwd=str(cwd or self.project),
            env=env,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def test_help_prints_usage(self) -> None:
        proc = self.run_install("--help")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("--project", proc.stdout)
        self.assertIn("--copy", proc.stdout)

    def test_global_default_falls_back_to_agents_dir(self) -> None:
        proc = self.run_install("--source", str(ROOT))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for skill in SKILLS:
            target = self.home / ".agents" / "skills" / skill / "SKILL.md"
            self.assertTrue(target.is_file(), f"missing {target}")
        self.assertIn("Next: run /setup", proc.stdout)

    def test_global_autodetects_existing_harness_dirs(self) -> None:
        gemini_dir = self.home / ".gemini" / "config" / "skills"
        claude_dir = self.home / ".claude" / "skills"
        gemini_dir.mkdir(parents=True)
        claude_dir.mkdir(parents=True)

        proc = self.run_install("--source", str(ROOT))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for base_dir in (gemini_dir, claude_dir):
            for skill in SKILLS:
                self.assertTrue((base_dir / skill / "SKILL.md").is_file())
        self.assertFalse((self.home / ".agents" / "skills").exists())

    def test_idempotent_rerun_and_refuses_foreign_overwrite(self) -> None:
        first = self.run_install("--source", str(ROOT))
        self.assertEqual(first.returncode, 0, first.stderr)
        second = self.run_install("--source", str(ROOT))
        self.assertEqual(second.returncode, 0, second.stderr)

        foreign = self.home / ".claude" / "skills" / "gate"
        foreign.mkdir(parents=True)
        (foreign / "SKILL.md").write_text("custom gate\n", encoding="utf-8")

        blocked = self.run_install("--source", str(ROOT), "--harness", "claude")
        self.assertNotEqual(blocked.returncode, 0)
        self.assertEqual((foreign / "SKILL.md").read_text(encoding="utf-8"), "custom gate\n")

        forced = self.run_install("--source", str(ROOT), "--harness", "claude", "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertTrue((foreign / "SKILL.md").is_file())
        self.assertNotEqual((foreign / "SKILL.md").read_text(encoding="utf-8"), "custom gate\n")

    def test_project_and_copy_modes(self) -> None:
        proc = self.run_install("--source", str(ROOT), "--project", "--copy")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for skill in SKILLS:
            skill_dir = self.project / ".agents" / "skills" / skill
            self.assertFalse(skill_dir.is_symlink(), f"{skill_dir} should be copied, not symlinked")
            self.assertTrue((skill_dir / "SKILL.md").is_file())

    def test_git_clone_from_local_bare_repo_works(self) -> None:
        proc = self.run_install("--source", f"file://{ROOT}")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        cached = self.home / ".local" / "share" / "bob-the-maker"
        self.assertTrue((cached / ".git").is_dir())
        for skill in SKILLS:
            self.assertTrue((self.home / ".agents" / "skills" / skill / "SKILL.md").is_file())

    def test_stdin_pipe_mode_works_like_curl_pipe_bash(self) -> None:
        env = os.environ.copy()
        env["HOME"] = str(self.home)
        env["XDG_DATA_HOME"] = str(self.home / ".local" / "share")
        proc = subprocess.run(
            ["bash", "-s", "--", "--source", str(ROOT)],
            input=INSTALL_SH.read_text(encoding="utf-8"),
            cwd=str(self.project),
            env=env,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for skill in SKILLS:
            self.assertTrue((self.home / ".agents" / "skills" / skill / "SKILL.md").is_file())

    def test_missing_git_and_invalid_harness_fail_cleanly(self) -> None:
        bad_harness = self.run_install("--source", str(ROOT), "--harness", "unknown")
        self.assertEqual(bad_harness.returncode, 2)
        self.assertIn("invalid --harness", bad_harness.stderr)

        empty_bin = self.base / "empty-bin"
        empty_bin.mkdir()
        no_git = self.run_install("--source", "https://example.invalid/repo.git", env_extra={"PATH": str(empty_bin)})
        self.assertEqual(no_git.returncode, 1)
        self.assertIn("git is required", no_git.stderr)

    def test_with_companions_installs_nested_and_flat_packs(self) -> None:
        mp_repo = self.base / "mock-mattpocock"
        (mp_repo / "skills" / "engineering" / "tdd").mkdir(parents=True)
        (mp_repo / "skills" / "engineering" / "tdd" / "SKILL.md").write_text("# TDD\n", encoding="utf-8")
        sp_repo = self.base / "mock-superpowers"
        (sp_repo / "skills" / "brainstorming").mkdir(parents=True)
        (sp_repo / "skills" / "brainstorming" / "SKILL.md").write_text("# Brainstorming\n", encoding="utf-8")
        imp_repo = self.base / "mock-impeccable"
        (imp_repo / ".claude" / "skills" / "impeccable").mkdir(parents=True)
        (imp_repo / ".claude" / "skills" / "impeccable" / "SKILL.md").write_text("# Impeccable\n", encoding="utf-8")

        proc = self.run_install(
            "--source",
            str(ROOT),
            "--with",
            "all",
            env_extra={
                "BOB_MATTPOCOCK_URL": str(mp_repo),
                "BOB_SUPERPOWERS_URL": str(sp_repo),
                "BOB_IMPECCABLE_URL": str(imp_repo),
            },
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for name in ("tdd", "brainstorming", "impeccable", *SKILLS):
            self.assertTrue((self.home / ".agents" / "skills" / name / "SKILL.md").is_file(), f"missing {name}")

        bad_comp = self.run_install("--source", str(ROOT), "--with", "bogus")
        self.assertEqual(bad_comp.returncode, 2)
        self.assertIn("invalid companion", bad_comp.stderr)

        fresh_home = self.base / "fresh-home"
        fresh_home.mkdir()
        no_mutation = subprocess.run(
            [shutil.which("bash") or "/bin/bash", str(INSTALL_SH), "--source", str(ROOT), "--with", "bogus"],
            cwd=str(self.project),
            env={**os.environ, "HOME": str(fresh_home), "XDG_DATA_HOME": str(fresh_home / ".local" / "share")},
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(no_mutation.returncode, 2)
        self.assertFalse((fresh_home / ".agents").exists())

        bad_remote = self.run_install(
            "--source",
            str(ROOT),
            "--with",
            "mattpocock",
            env_extra={"BOB_MATTPOCOCK_URL": "file:///nonexistent-companion-repo"},
        )
        self.assertEqual(bad_remote.returncode, 1)
        self.assertIn("npx skills@latest add mattpocock/skills", bad_remote.stderr)
        self.assertNotIn("impeccable", bad_remote.stderr)
        self.assertNotIn("fatal:", bad_remote.stderr)

        empty_comp = self.base / "empty-comp"
        empty_comp.mkdir()
        empty_proc = self.run_install(
            "--source",
            str(ROOT),
            "--with",
            "superpowers",
            env_extra={"BOB_SUPERPOWERS_URL": str(empty_comp)},
        )
        self.assertEqual(empty_proc.returncode, 1)
        self.assertIn("no prebuilt SKILL.md files", empty_proc.stderr)


if __name__ == "__main__":
    unittest.main()
