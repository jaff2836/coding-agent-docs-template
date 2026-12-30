from __future__ import annotations

import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "scripts"))
import export_template as EXPORT_TEMPLATE  # noqa: E402
import installer as INSTALLER  # noqa: E402
sys.path.insert(0, str(REPOSITORY_ROOT / "tests"))
from git_env import isolate_git_environment  # noqa: E402


def _ignore_generated(_directory: str, names: list[str]) -> list[str]:
    return [name for name in names if name == "__pycache__" or name.endswith(".pyc")]


class ExportTemplateTests(unittest.TestCase):
    def setUp(self) -> None:
        isolate_git_environment(self)
        self.temporary = tempfile.TemporaryDirectory(prefix="template-export-test-")
        self.temp_root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def symlink_or_skip(
        self, link: Path, target: str | Path, *, target_is_directory: bool = False
    ) -> None:
        try:
            link.symlink_to(target, target_is_directory=target_is_directory)
        except NotImplementedError as exc:
            self.skipTest("symlink creation is unavailable: %s" % exc)
        except OSError as exc:
            if getattr(exc, "winerror", None) == 1314:
                self.skipTest("symlink creation requires Windows privileges: %s" % exc)
            raise

    def assert_materialized_file_mode(self, path: Path) -> None:
        mode = stat.S_IMODE(path.stat().st_mode)
        if os.name == "nt":
            self.assertTrue(mode & stat.S_IWRITE)
        else:
            self.assertEqual(mode, 0o644)

    def expected_paths(self) -> tuple[str, ...]:
        manifest = json.loads(
            (REPOSITORY_ROOT / "locales/manifest.json").read_text(encoding="utf-8")
        )
        return tuple(
            sorted(
                manifest["artifact"]["common_paths"]
                + manifest["artifact"]["localized_paths"]
            )
        )

    def git(self, *arguments: str, cwd: Path | None = None) -> None:
        env = dict(
            os.environ,
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_CONFIG_NOSYSTEM="1",
            GIT_ATTR_NOSYSTEM="1",
            GIT_AUTHOR_NAME="Fixture",
            GIT_AUTHOR_EMAIL="fixture@example.test",
            GIT_COMMITTER_NAME="Fixture",
            GIT_COMMITTER_EMAIL="fixture@example.test",
        )
        subprocess.run(
            ["git", "-c", "core.attributesFile=", *arguments],
            cwd=cwd, env=env, check=True, capture_output=True,
        )

    def test_payload_gitattributes_lists_exactly_the_template_paths(self) -> None:
        # D-046: README.md, LICENSE, and .gitignore usually belong to the project.
        text = (REPOSITORY_ROOT / "template/common/.gitattributes").read_text(
            encoding="utf-8"
        )
        rules = [line for line in text.splitlines() if line and not line.startswith("#")]
        self.assertEqual(
            rules,
            [
                "/%s text eol=lf" % path
                for path in self.expected_paths()
                if path not in (".gitignore", "LICENSE", "README.md")
            ],
        )

    def test_exported_gitattributes_keep_only_template_files_lf(self) -> None:
        project = self.temp_root / "project"
        EXPORT_TEMPLATE.export_locale(
            REPOSITORY_ROOT, "ko", project, require_complete=True
        )
        (project / "own.md").write_bytes(b"project\nfile\n")
        self.git("init", "--quiet", str(project))
        self.git("add", "--all", cwd=project)
        self.git("commit", "--quiet", "-m", "apply", cwd=project)
        clone = self.temp_root / "clone"
        self.git(
            "-c", "core.autocrlf=true", "clone", "--quiet",
            "-c", "core.autocrlf=true", str(project), str(clone),
        )
        self.assertEqual(
            {
                path
                for path in (*self.expected_paths(), "own.md")
                if b"\r\n" in (clone / path).read_bytes()
            },
            {".gitignore", "LICENSE", "README.md", "own.md"},
        )

    def test_exports_each_locale_with_exact_inventory_and_bytes(self) -> None:
        for locale in ("en", "ko"):
            with self.subTest(locale=locale):
                output = self.temp_root / locale
                members = EXPORT_TEMPLATE.export_locale(
                    REPOSITORY_ROOT, locale, output, require_complete=True
                )
                self.assertEqual(members, self.expected_paths())
                actual = tuple(
                    sorted(
                        path.relative_to(output).as_posix()
                        for path in output.rglob("*")
                        if path.is_file()
                    )
                )
                self.assertEqual(actual, members)
                self.assertFalse((output / "locales").exists())
                self.assertFalse((output / "docs/changes/2026-09-09-multilingual-template").exists())
                for relative in members:
                    source_root = (
                        REPOSITORY_ROOT / "template/common"
                        if (REPOSITORY_ROOT / "template/common" / relative).is_file()
                        else REPOSITORY_ROOT / "locales" / locale
                    )
                    target = output / relative
                    self.assertEqual(target.read_bytes(), (source_root / relative).read_bytes())
                    self.assert_materialized_file_mode(target)

                completed = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "unittest",
                        "discover",
                        "-s",
                        "tests",
                        "-p",
                        "test_check_docs.py",
                        "-v",
                    ],
                    cwd=output,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    check=False,
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_template_owned_docs_live_under_docs_template(self) -> None:
        moved = (
            "docs/template/DESIGN_DOCS_GUIDE.md", "docs/template/DOCS_GUIDE.md",
            "docs/template/TEMPLATE_GUIDE.md", "docs/template/CHANGELOG_GUIDE.md",
            "docs/template/changes/01-CHANGE.md", "docs/template/changes/01-INTENT.md",
            "docs/template/changes/02-SPEC.md", "docs/template/changes/03-PLAN.md",
        )
        old = (
            "docs/01-DESIGN.md", "docs/template/DESIGN.md", "docs/DOCS_GUIDE.md", "docs/TEMPLATE_GUIDE.md",
            "docs/CHANGELOG_GUIDE.md", "docs/changes/_template/01-CHANGE.md",
        )
        for locale in ("en", "ko"):
            with self.subTest(locale=locale):
                members = EXPORT_TEMPLATE.export_locale(
                    REPOSITORY_ROOT, locale, self.temp_root / locale
                )
                for relative in moved + ("docs/TEMPLATE_RECORD.md",):
                    self.assertIn(relative, members)
                for relative in old:
                    self.assertNotIn(relative, members)
                self.assertEqual([path for path in members if "/skills/change-design/" in path], [])

    def test_tool_files_are_templates_that_work_once_copied(self) -> None:
        # D-037 R-017: a fresh artifact has no .cursor/ or .omp/; a project that
        # copies the templates to the tool paths still passes the checker.
        copies = (
            ("docs/template/tools/BUGBOT.md", ".cursor/BUGBOT.md"),
            ("docs/template/tools/WATCHDOG.md", ".omp/WATCHDOG.md"),
        )
        for locale in ("en", "ko"):
            with self.subTest(locale=locale):
                output = self.temp_root / locale
                members = EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, locale, output)
                for template, tool in copies:
                    self.assertIn(template, members)
                    self.assertNotIn(tool, members)
                fresh = subprocess.run(
                    [sys.executable, "scripts/check-docs.py"],
                    cwd=output, capture_output=True, text=True, encoding="utf-8", check=False,
                )
                self.assertEqual(fresh.returncode, 0, fresh.stdout + fresh.stderr)
                self.assertIn("BUGBOT.md omitted (allowed)", fresh.stdout)
                self.assertIn("WATCHDOG.md omitted (allowed)", fresh.stdout)
                for template, tool in copies:
                    (output / tool).parent.mkdir()
                    (output / tool).write_bytes((output / template).read_bytes())
                copied = subprocess.run(
                    [sys.executable, "scripts/check-docs.py"],
                    cwd=output, capture_output=True, text=True, encoding="utf-8", check=False,
                )
                self.assertEqual(copied.returncode, 0, copied.stdout + copied.stderr)
                self.assertIn("WATCHDOG.md import: @../docs/REVIEW.md", copied.stdout)
                self.assertIn("Invariant lists match", copied.stdout)

    def test_license_is_the_only_decide_path(self) -> None:
        # D-037 R-018: the tool files became copy templates; LICENSE stays decide.
        manifest = json.loads(
            (REPOSITORY_ROOT / "locales/manifest.json").read_text(encoding="utf-8")
        )
        policies = manifest["artifact"]["adoption_policy"]
        self.assertEqual(
            sorted(path for path, policy in policies.items() if policy == "decide"),
            ["LICENSE"],
        )

    def test_long_term_design_template_replaces_the_extension_document(self) -> None:
        for locale in ("en", "ko"):
            with self.subTest(locale=locale):
                output = self.temp_root / locale
                members = EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, locale, output)
                self.assertIn("docs/template/LONG-TERM-DESIGN.md", members)
                self.assertNotIn("docs/10-EXTENSION.md", members)
                # A project copies the template to docs/designs/ and the artifact
                # checker still passes there.
                designs = output / "docs/designs"
                designs.mkdir()
                (designs / "sample.md").write_bytes(
                    (output / "docs/template/LONG-TERM-DESIGN.md").read_bytes()
                )
                completed = subprocess.run(
                    [sys.executable, "scripts/check-docs.py"],
                    cwd=output, capture_output=True, text=True, encoding="utf-8", check=False,
                )
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_artifact_without_installer_skipped_skills_passes_check_docs(self) -> None:
        for locale in ("en", "ko"):
            for skills in ("agents", "none"):
                with self.subTest(locale=locale, skills=skills):
                    output = self.temp_root / ("%s-%s" % (locale, skills))
                    members = EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, locale, output)
                    skipped = [
                        name for name in members if INSTALLER._skill_excluded(name, skills)
                    ]
                    self.assertEqual(len(skipped), 20 if skills == "agents" else 44)
                    for name in skipped:
                        (output / name).unlink()
                    completed = subprocess.run(
                        [sys.executable, "scripts/check-docs.py"],
                        cwd=output, capture_output=True, text=True, encoding="utf-8",
                        check=False,
                    )
                    self.assertEqual(
                        completed.returncode, 0, completed.stdout + completed.stderr
                    )
                    if skills == "none":
                        self.assertIn("Bundled skills omitted (allowed)", completed.stdout)
                    # A fresh artifact still has the template's own LICENSE.
                    self.assertIn("Warning: LICENSE is still the template's", completed.stdout)

    def test_deleting_optional_files_needs_no_change_under_docs_template(self) -> None:
        deletable = (
            "LICENSE", "docs/template/TEMPLATE_GUIDE.md",
        )
        for locale in ("en", "ko"):
            with self.subTest(locale=locale):
                output = self.temp_root / locale
                EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, locale, output)
                template = output / "docs/template"
                before = {
                    path.relative_to(output).as_posix(): path.read_bytes()
                    for path in template.rglob("*") if path.is_file()
                }
                for relative in deletable:
                    (output / relative).unlink()
                # The adopter only drops links in project-owned documents.
                deleted_names = tuple(Path(relative).name for relative in deletable)
                for path in output.rglob("*.md"):
                    if template in path.parents:
                        continue
                    text = path.read_text(encoding="utf-8")
                    pattern = r"\[([^\]]*)\]\(([^)\s]*(?:%s)(?:#[^)\s]*)?)\)" % "|".join(
                        re.escape(name) for name in deleted_names
                    )
                    path.write_text(re.sub(pattern, r"\1", text), encoding="utf-8", newline="\n")
                completed = subprocess.run(
                    [sys.executable, "scripts/check-docs.py"],
                    cwd=output, capture_output=True, text=True, encoding="utf-8", check=False,
                )
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                self.assertNotIn("Warning: LICENSE", completed.stdout)
                after = {
                    path.relative_to(output).as_posix(): path.read_bytes()
                    for path in template.rglob("*") if path.is_file()
                }
                del before["docs/template/TEMPLATE_GUIDE.md"]
                self.assertEqual(after, before)

    def test_accepts_an_existing_empty_output(self) -> None:
        output = self.temp_root / "empty"
        output.mkdir()
        EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, "en", output)
        self.assertTrue((output / "AGENTS.md").is_file())


    def test_publish_failure_restores_the_existing_empty_output(self) -> None:
        output = self.temp_root / "empty"
        output.mkdir()
        with patch.object(EXPORT_TEMPLATE.os, "replace", side_effect=OSError("simulated")):
            with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "cannot publish"):
                EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, "en", output)
        self.assertTrue(output.is_dir())
        self.assertEqual(list(output.iterdir()), [])

    def test_rejects_unsupported_locale_and_nonempty_output(self) -> None:
        with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "unsupported locale"):
            EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, "fr", self.temp_root / "fr")

        output = self.temp_root / "occupied"
        output.mkdir()
        (output / "keep.txt").write_text("keep\n", encoding="utf-8")
        with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "empty directory"):
            EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, "en", output)
        self.assertEqual((output / "keep.txt").read_text(encoding="utf-8"), "keep\n")

    def test_source_failure_does_not_publish_partial_output(self) -> None:
        fixture = self.temp_root / "repository"
        shutil.copytree(
            REPOSITORY_ROOT / "locales", fixture / "locales", ignore=_ignore_generated
        )
        shutil.copytree(
            REPOSITORY_ROOT / "template", fixture / "template", ignore=_ignore_generated
        )
        shutil.copytree(
            REPOSITORY_ROOT / "optional-skills",
            fixture / "optional-skills",
            ignore=_ignore_generated,
        )
        fixture.joinpath("docs").mkdir()
        shutil.copy2(REPOSITORY_ROOT / "docs/MAINTAINER.md", fixture / "docs/MAINTAINER.md")
        (fixture / "locales/en/README.md").unlink()
        output = self.temp_root / "failed-output"
        with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "missing source file"):
            EXPORT_TEMPLATE.export_locale(fixture, "en", output)
        self.assertFalse(output.exists())

    def test_rejects_output_inside_source_repository(self) -> None:
        with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "outside"):
            EXPORT_TEMPLATE.export_locale(
                REPOSITORY_ROOT, "en", REPOSITORY_ROOT / "generated-artifact"
            )

    def test_rejects_a_symlink_output_without_touching_its_target(self) -> None:
        target = self.temp_root / "target"
        target.mkdir()
        output = self.temp_root / "linked-output"
        self.symlink_or_skip(output, target, target_is_directory=True)
        with self.assertRaisesRegex(EXPORT_TEMPLATE.ExportError, "symlink"):
            EXPORT_TEMPLATE.export_locale(REPOSITORY_ROOT, "en", output)
        self.assertEqual(tuple(target.iterdir()), ())

    def test_cli_help_is_available(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(REPOSITORY_ROOT / "scripts/export-template.py"), "--help"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("--locale", completed.stdout)


if __name__ == "__main__":
    unittest.main()
