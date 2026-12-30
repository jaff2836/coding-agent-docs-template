from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import re
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_docs", REPOSITORY_ROOT / "scripts" / "check-docs.py"
)
assert SPEC is not None and SPEC.loader is not None
CHECK_DOCS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_DOCS)


def write(root: Path, relative_path: str, content: str) -> None:
    path = root / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def change_form_source(name: str = "01-CHANGE.md") -> Path:
    materialized = REPOSITORY_ROOT / "docs/template/changes" / name
    if materialized.is_file():
        return materialized
    return REPOSITORY_ROOT.parents[1] / "locales/en/docs/template/changes" / name


def combined_form_source() -> Path:
    return change_form_source()


def long_term_design_source() -> Path:
    materialized = REPOSITORY_ROOT / "docs/template/LONG-TERM-DESIGN.md"
    if materialized.is_file():
        return materialized
    return REPOSITORY_ROOT.parents[1] / "locales/en/docs/template/LONG-TERM-DESIGN.md"


def skill_entry(name: str) -> str:
    """An entry file of a bundled skill; the marker tells it from a project's own."""

    return "# Skill\n\n<!-- template-skill-contract:%s:v1 -->\n" % name


def write_minimal_artifact(root: Path) -> None:
    write(root, "AGENTS.md", "# Project\n")
    write(root, "CLAUDE.md", "@AGENTS.md\n")
    write(
        root,
        "docs/template/DOCS_GUIDE.md",
        "# Documentation Guide\n\n- **Template version:** 1.0.0\n",
    )
    write(root, ".agents/skills/design-docs/SKILL.md", skill_entry("design-docs"))
    write(root, ".agents/skills/project-analysis/SKILL.md", skill_entry("project-analysis"))
    write(root, ".agents/skills/review-round/SKILL.md", skill_entry("review-round"))
    for name in ("design-docs", "review-round"):
        write(root, ".agents/skills/%s/references/fallback.md" % name, "# Fallback\n")
    for name in ("review-method.md", "report-and-publish.md"):
        write(root, ".agents/skills/pr-review/references/%s" % name, "# Review\n")
    write(root, ".agents/skills/pr-review/references/workflow.md", "# Workflow\n")
    for skill in ("bugfix", "refactor", "project-analysis"):
        for name in ("workflow.md", "analysis.md", "proposal.md" if skill == "refactor" else "report.md"):
            write(root, ".agents/skills/%s/references/%s" % (skill, name), "# Analysis\n")
    for name in ("bugfix", "pr-review", "refactor", "review-round"):
        if name != "review-round":
            write(root, ".agents/skills/%s/SKILL.md" % name, skill_entry(name))
        write(
            root,
            ".agents/skills/%s/agents/openai.yaml" % name,
            "policy:\n  allow_implicit_invocation: false\n",
        )


class CheckDocsTests(unittest.TestCase):
    def test_non_utf8_files_are_named_and_other_checks_still_run(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, "docs/가이드.md", "# Guide\n")
            write(root, "docs/other.md", "[x](./MISSING.md)\n")
            legacy = "# 문서\n\n[가이드](./가이드.md)\n".encode("cp949")
            (root / "docs/legacy.md").write_bytes(legacy)
            config = ".agents/skills/bugfix/agents/openai.yaml"
            (root / config).write_bytes(b"\xff\xfe" + (root / config).read_bytes())
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                try:
                    result = CHECK_DOCS.run_checks(root)
                except UnicodeDecodeError as error:
                    self.fail("the checker stopped at a non-UTF-8 file: %s" % error)
            self.assertEqual(result, 1)
            errors = stderr.getvalue().splitlines()
            self.assertIn("docs/legacy.md is not UTF-8 text (first invalid byte at offset 2)", errors)
            self.assertIn("%s is not UTF-8 text (first invalid byte at offset 0)" % config, errors)
            self.assertTrue(any("docs/other.md: ./MISSING.md" in line for line in errors), errors)
            self.assertEqual(sum("docs/legacy.md" in line for line in errors), 1, errors)

    def test_fallback_reference_is_required_and_copies_match(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            relative = ".agents/skills/design-docs/references/fallback.md"
            copy = ".claude/skills/design-docs/references/fallback.md"
            (root / relative).unlink()
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertIn("Skill files are missing: %s, %s" % (relative, copy), errors)
            write(root, relative, "# Fallback\n")
            write(root, ".claude/skills/design-docs/SKILL.md", skill_entry("design-docs"))
            write(root, copy, "# Different\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertTrue(any("Skill copies differ" in error and relative in error for error in errors))

    def test_reference_cannot_escape_its_skill_directory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            ref = root / ".agents/skills/design-docs/references/fallback.md"
            ref.unlink()
            other = root / ".agents/skills/review-round/references/fallback.md"
            self.symlink_or_skip(ref, other)
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertTrue(any("symlink or junction" in error for error in errors), errors)

    def test_reference_folder_cannot_be_a_junction_to_the_other_copy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, ".claude/skills/design-docs/SKILL.md", skill_entry("design-docs"))
            source = root / ".agents/skills/design-docs/references"
            link = root / ".claude/skills/design-docs/references"
            if os.name == "nt":
                subprocess.run(
                    ["cmd", "/c", "mklink", "/J", str(link), str(source)],
                    check=True,
                    stdout=subprocess.DEVNULL,
                )
            else:
                self.symlink_or_skip(link, source, target_is_directory=True)
            errors = []
            # A junction is not a symlink, so the check must not rely on is_symlink.
            with patch.object(CHECK_DOCS, "ROOT", root), patch.object(
                Path, "is_symlink", return_value=False
            ):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertIn(
                "Skill reference must not be reached through a symlink or junction: "
                ".claude/skills/design-docs/references/fallback.md",
                errors,
            )

    def test_installed_copy_cannot_omit_its_reference(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, ".claude/skills/design-docs/SKILL.md", skill_entry("design-docs"))
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertTrue(any("Skill copy is missing" in error and "fallback.md" in error for error in errors), errors)

    def test_reference_alone_is_not_an_omitted_bundle(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, ".agents/skills/design-docs/references/fallback.md", "# Fallback\n")
            with patch.object(CHECK_DOCS, "ROOT", root):
                self.assertFalse(CHECK_DOCS.bundled_skills_omitted())

    def test_reference_without_its_skill_entry_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, ".claude/skills/design-docs/references/fallback.md", "# Fallback\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertTrue(any("Skill entry is missing" in error for error in errors), errors)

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

    def test_codex_policy_must_be_boolean_false(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / ".agents/skills/review-round/SKILL.md"
            config = root / ".agents/skills/review-round/agents/openai.yaml"
            config.parent.mkdir(parents=True)
            skill.write_text(skill_entry("review-round"), encoding="utf-8")

            for value in ("true", '"false"', "false#note", "fAlSe", "missing"):
                if value == "missing":
                    config.write_text("policy: {}\n", encoding="utf-8")
                else:
                    config.write_text(
                        "policy:\n  allow_implicit_invocation: %s\n" % value,
                        encoding="utf-8",
                    )
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_skill_configs(errors, [])
                self.assertTrue(errors, value)

            for document in (
                "policy:\n  allow_implicit_invocation:false\n",
                "policy:#note\n  allow_implicit_invocation: false\n",
            ):
                config.write_text(document, encoding="utf-8")
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_skill_configs(errors, [])
                self.assertTrue(errors, document)

            for value in ("false", "False", "FALSE", "false # explicit only"):
                config.write_text(
                    "policy:\n  allow_implicit_invocation: %s\n" % value,
                    encoding="utf-8",
                )
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_skill_configs(errors, [])
                self.assertEqual(errors, [], value)

            config.write_text(
                "policy: # note\n  allow_implicit_invocation: false\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_configs(errors, [])
            self.assertEqual(errors, [])

            for duplicate in (
                "policy:\n"
                "  allow_implicit_invocation: false\n"
                "  allow_implicit_invocation: invalid\n",
                "policy:\n"
                "  allow_implicit_invocation: false\n"
                "  allow_implicit_invocation: false\n",
            ):
                config.write_text(duplicate, encoding="utf-8")
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_skill_configs(errors, [])
                self.assertTrue(errors, duplicate)

    def test_watchdog_must_import_exactly_the_canonical_review_policy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "AGENTS.md", "# Project\n")
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(root, "README.md", "# Readme\n")
            write(root, "docs/REVIEW.md", "# Review\n")

            for body in (
                "@../README.md\n",
                "@../docs/REVIEW.md\n@../README.md\n",
                "@../docs/REVIEW.md\n@../docs/REVIEW.md\n",
            ):
                write(root, ".omp/WATCHDOG.md", body)
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_imports(errors, [])
                self.assertIn("must import exactly", "\n".join(errors), body)

            write(root, ".omp/WATCHDOG.md", "@../docs/REVIEW.md\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_imports(errors, [])
            self.assertEqual(errors, [])

    def test_checkout_parent_named_build_does_not_skip_docs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "build" / "repository"
            document = root / "docs/BROKEN.md"
            document.parent.mkdir(parents=True)
            document.write_text("[missing](./missing.txt)\n", encoding="utf-8")

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertTrue(errors)

    def test_artifact_root_agents_file_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            root.mkdir()
            outside = parent / "AGENTS.md"
            outside.write_text("# External instructions\n", encoding="utf-8")
            self.symlink_or_skip(root / "AGENTS.md", outside)

            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(root)
            self.assertEqual(result, 2)
            self.assertIn("AGENTS.md was not found", stderr.getvalue())

    def test_optional_skill_copy_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            outside = parent / "SKILL.md"
            write(root, ".agents/skills/design-docs/SKILL.md", skill_entry("design-docs"))
            outside.write_text("# Design\n", encoding="utf-8")
            copy = root / ".claude/skills/design-docs/SKILL.md"
            copy.parent.mkdir(parents=True)
            self.symlink_or_skip(copy, outside)

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root), patch.object(
                CHECK_DOCS,
                "SKILL_PAIRS",
                [
                    (
                        ".agents/skills/design-docs/SKILL.md",
                        ".claude/skills/design-docs/SKILL.md",
                    )
                ],
            ):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertIn("escapes artifact root", "\n".join(errors))

    def test_links_imports_and_section_targets_cannot_escape_artifact(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            outside = parent / "OUTSIDE.md"
            outside.write_text("# Outside\n## 1. Existing\n", encoding="utf-8")
            write(root, "docs/SOURCE.md", "[outside](../../OUTSIDE.md) §1\n")
            write(root, ".omp/WATCHDOG.md", "@../../OUTSIDE.md\n")

            link_errors = []
            import_errors = []
            section_errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(link_errors, [])
                CHECK_DOCS.check_imports(import_errors, [])
                CHECK_DOCS.check_section_refs(section_errors, [])

            self.assertIn("escapes artifact root", "\n".join(link_errors))
            self.assertIn("escapes artifact root", "\n".join(import_errors))
            self.assertIn("document target does not exist", "\n".join(section_errors))

    def test_markdown_directory_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            outside = parent / "handbook"
            outside.mkdir()
            write(outside, "BROKEN.md", "[missing](./MISSING.md)\n")
            root.mkdir()
            self.symlink_or_skip(
                root / "handbook", outside, target_is_directory=True
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("Markdown directory escapes artifact root", "\n".join(errors))

    def test_markdown_file_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            outside = parent / "OUTSIDE.md"
            outside.write_text("# Outside\n", encoding="utf-8")
            link = root / ".omp/WATCHDOG.md"
            link.parent.mkdir(parents=True)
            self.symlink_or_skip(link, outside)

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])

            self.assertIn("Markdown source escapes artifact root", "\n".join(errors))

    def test_markdown_path_must_be_a_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "not-a-file.md").mkdir()

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])

            self.assertIn("Markdown source is not a file: not-a-file.md", errors)

    def test_skipped_directories_are_pruned_before_descent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/README.md", "# Docs\n")

            def fake_walk(path: Path, *, topdown: bool, followlinks: bool, onerror=None):
                self.assertEqual(path, root)
                self.assertTrue(topdown)
                self.assertFalse(followlinks)
                child_directories = ["node_modules", "docs"]
                yield root, child_directories, []
                self.assertEqual(child_directories, ["docs"])
                yield root / "docs", [], ["README.md"]

            with patch.object(CHECK_DOCS, "ROOT", root), patch.object(
                CHECK_DOCS.os, "walk", side_effect=fake_walk
            ):
                files = CHECK_DOCS.md_files([])

            self.assertEqual(files, [root / "docs/README.md"])

    def test_malformed_external_uri_does_not_crash_link_check(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "README.md", "[external](http://[invalid)\n")

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])

            self.assertEqual(errors, [])

    def test_named_section_target_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "artifact"
            outside = parent / "OUTSIDE.md"
            outside.write_text("# Outside\n## 1. Existing\n", encoding="utf-8")
            write(root, "docs/SOURCE.md", "PROJECT §1\n")
            project = root / "docs/00-PROJECT.md"
            self.symlink_or_skip(project, outside)

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])

            self.assertIn("escapes artifact root", "\n".join(errors))

    def test_invariant_continuation_lines_are_compared_across_locales(self) -> None:
        source = """# Review
## 6. Any translated heading
<!-- template-section:project-invariants -->

<!-- template-example:project-invariant -->
- **Example:** ignored
- **Rule:** shared first line
  source-only continuation
"""
        copy = """# Bugbot
## 완전히 다른 제목
<!-- template-section:project-invariants -->

- **Rule:** shared first line
  different continuation
"""
        self.assertNotEqual(
            CHECK_DOCS.section_bullets(
                source,
                CHECK_DOCS.PROJECT_INVARIANTS_MARKER,
                CHECK_DOCS.PROJECT_INVARIANT_EXAMPLE_MARKER,
            ),
            CHECK_DOCS.section_bullets(
                copy, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
            ),
        )

    def test_example_is_omitted_only_while_marker_labels_an_example(self) -> None:
        without_example_marker = """# Review
## Invariants
<!-- template-section:project-invariants -->

- **First real invariant**
- **Second real invariant**
"""
        copy = """# Bugbot
## Invariants
<!-- template-section:project-invariants -->

- **Second real invariant**
"""
        source_bullets = CHECK_DOCS.section_bullets(
            without_example_marker,
            CHECK_DOCS.PROJECT_INVARIANTS_MARKER,
            CHECK_DOCS.PROJECT_INVARIANT_EXAMPLE_MARKER,
        )
        copy_bullets = CHECK_DOCS.section_bullets(
            copy, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
        )
        self.assertNotEqual(source_bullets, copy_bullets)
        self.assertEqual(source_bullets[0], "- **First real invariant**")

        with_example_marker = without_example_marker.replace(
            "- **First real invariant**",
            "<!-- template-example:project-invariant -->\n"
            "- **Example:** template-only rule",
        )
        self.assertEqual(
            CHECK_DOCS.section_bullets(
                with_example_marker,
                CHECK_DOCS.PROJECT_INVARIANTS_MARKER,
                CHECK_DOCS.PROJECT_INVARIANT_EXAMPLE_MARKER,
            ),
            copy_bullets,
        )

        marker_before_real_rule = without_example_marker.replace(
            "- **First real invariant**",
            "<!-- template-example:project-invariant -->\n"
            "- **First real invariant**",
        )
        with self.assertRaises(ValueError):
            CHECK_DOCS.section_bullets(
                marker_before_real_rule,
                CHECK_DOCS.PROJECT_INVARIANTS_MARKER,
                CHECK_DOCS.PROJECT_INVARIANT_EXAMPLE_MARKER,
            )

    def test_section_markers_must_exist_once_and_follow_the_heading(self) -> None:
        missing = """# Review
## Invariants
- **Rule**
"""
        misplaced = """# Review
## Invariants
Translated guidance
<!-- template-section:project-invariants -->
- **Rule**
"""
        duplicate = """# Review
## Invariants
<!-- template-section:project-invariants -->
<!-- template-section:project-invariants -->
- **Rule**
"""
        for text in (missing, misplaced, duplicate):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    CHECK_DOCS.section_bullets(
                        text, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
                    )

    def test_example_marker_must_precede_a_top_level_bullet(self) -> None:
        misplaced = """# Review
## Invariants
<!-- template-section:project-invariants -->

<!-- template-example:project-invariant -->
Translated guidance
- **Rule**
"""
        with self.assertRaises(ValueError):
            CHECK_DOCS.section_bullets(
                misplaced,
                CHECK_DOCS.PROJECT_INVARIANTS_MARKER,
                CHECK_DOCS.PROJECT_INVARIANT_EXAMPLE_MARKER,
            )

    def test_indented_code_bullet_is_not_a_top_level_invariant(self) -> None:
        text = """# Review
## Invariants
<!-- template-section:project-invariants -->

    - **Code example:** not an invariant
 - **Rule A:** first invariant
 - **Rule B:** second invariant
- **Rule C:** shallower invariant
"""
        self.assertEqual(
            CHECK_DOCS.section_bullets(
                text, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
            ),
            [
                "- **Rule A:** first invariant",
                "- **Rule B:** second invariant",
                "- **Rule C:** shallower invariant",
            ],
        )

    def test_markdown_line_context_recognizes_blockquote_fences(self) -> None:
        text = (
            "> ```markdown\n"
            "> [decoy](./TARGET.md)\n"
            "> ```\n"
            "Visible prose\n"
        )
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(text),
            ((False, False), (False, False), (False, False), (True, True)),
        )

        root_fence = (
            "```markdown\n"
            "> ```\n"
            "[decoy](./TARGET.md)\n"
            "```\n"
            "Visible prose\n"
        )
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(root_fence),
            (
                (False, False),
                (False, False),
                (False, False),
                (False, False),
                (True, True),
            ),
        )

        unclosed_quote_fence = "> ```markdown\n> decoy\nVisible prose\n"
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(unclosed_quote_fence),
            ((False, False), (False, False), (True, True)),
        )

        fence_inside_comment = (
            "<!--\n"
            "```markdown\n"
            "## 99. Commented decoy\n"
            "-->\n"
            "## 1. Visible heading\n"
        )
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(fence_inside_comment),
            (
                (True, True),
                (True, False),
                (True, False),
                (True, False),
                (True, True),
            ),
        )

    def test_inline_code_comment_delimiter_does_not_mask_following_prose(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "`<!--` is an inline-code example.\n"
                "[missing](./MISSING.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("MISSING.md", "\n".join(errors))

    def test_escaped_backtick_does_not_open_code_span(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "Use \\` as a literal delimiter.\n"
                "[broken](./MISSING.md)\n"
                "Use \\` again.\n"
                "\n"
                "A \\``span\n"
                "[code](./CODE.md)` stays code.\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("MISSING.md", "\n".join(errors))
            self.assertNotIn("CODE.md", "\n".join(errors))

    def test_code_span_does_not_cross_blank_line(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "Open ` here.\n"
                "\n"
                "[missing](./MISSING.md)\n"
                "\n"
                "Then `code`.\n"
                "\n"
                "A `multi-line\n"
                "[code](./CODE.md)` span.\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("MISSING.md", "\n".join(errors))
            self.assertNotIn("CODE.md", "\n".join(errors))

    def test_indented_list_examples_are_code_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "    - [top](./MISSING-TOP.md)\n"
                "    - [continued](./MISSING-CONTINUED.md)\n"
                "\n"
                "Paragraph.\n"
                "\n"
                "    1. [ordered](./MISSING-ORDERED.md)\n"
                "\n"
                "- item\n"
                "\n"
                "      - [nested](./MISSING-NESTED.md)\n"
                "\n"
                "- [real](./MISSING-REAL.md)\n"
                "  - [inner](./MISSING-INNER.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for example in ("TOP", "CONTINUED", "ORDERED", "NESTED"):
                self.assertNotIn("MISSING-%s.md" % example, report)
            self.assertIn("MISSING-REAL.md", report)
            self.assertIn("MISSING-INNER.md", report)

    def test_list_fence_ends_with_its_list_item(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "- item\n"
                "\n"
                "  ```text\n"
                "  [inside](./INSIDE.md)\n"
                "\n"
                "[after list](./MISSING-AFTER-LIST.md)\n"
                "\n"
                "- outer\n"
                "  - inner\n"
                "\n"
                "    ```text\n"
                "    [nested](./NESTED.md)\n"
                "  [outer prose](./MISSING-OUTER.md)\n"
                "\n"
                "> - quoted\n"
                ">\n"
                ">   ```text\n"
                ">   [quoted](./QUOTED.md)\n"
                ">\n"
                "> [quote prose](./MISSING-QUOTE.md)\n"
                "\n"
                "- closed\n"
                "\n"
                "  ```text\n"
                "  [closed](./CLOSED.md)\n"
                "  ```\n"
                "  [after fence](./MISSING-AFTER-FENCE.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for example in ("INSIDE", "NESTED", "QUOTED", "CLOSED"):
                self.assertNotIn("/%s.md" % example, report)
            for prose in ("AFTER-LIST", "OUTER", "QUOTE", "AFTER-FENCE"):
                self.assertIn("MISSING-%s.md" % prose, report)

    def test_html_block_ends_with_its_container(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "> <pre>\n"
                "> [quoted](./QUOTED.md)\n"
                "\n"
                "[after quote](./MISSING-AFTER-QUOTE.md)\n"
                "\n"
                "- <pre>\n"
                "  [listed](./LISTED.md)\n"
                "\n"
                "[after list](./MISSING-AFTER-LIST.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for example in ("QUOTED", "LISTED"):
                self.assertNotIn("/%s.md" % example, report)
            for prose in ("AFTER-QUOTE", "AFTER-LIST"):
                self.assertIn("MISSING-%s.md" % prose, report)

    def test_one_line_backtick_span_is_not_a_fence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "```[span](./SPAN.md)```\n"
                "\n"
                "[broken](./MISSING.md)\n"
                "\n"
                "```text\n"
                "[fenced](./FENCED.md)\n"
                "```\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertIn("MISSING.md", report)
            self.assertNotIn("SPAN.md", report)
            self.assertNotIn("FENCED.md", report)

    def test_code_block_backticks_do_not_hide_comment_openers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "~~~text\n"
                "`\n"
                "~~~\n"
                "<!--\n"
                "[fenced](./FENCED.md)\n"
                "-->\n"
                "`code`\n"
                "\n"
                "Intro.\n"
                "\n"
                "    `\n"
                "<!--\n"
                "[indented](./INDENTED.md)\n"
                "-->\n"
                "`code`\n"
                "\n"
                "[real](./MISSING-REAL.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertIn("MISSING-REAL.md", report)
            self.assertNotIn("FENCED.md", report)
            self.assertNotIn("INDENTED.md", report)

    def test_quoted_list_ends_with_its_blockquote(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "> - item\n"
                "\n"
                "    [example](./EXAMPLE.md)\n"
                "\n"
                "> - item\n"
                ">\n"
                ">       [quoted code](./QUOTED-CODE.md)\n"
                ">\n"
                ">   [item prose](./MISSING-ITEM.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertNotIn("EXAMPLE.md", report)
            self.assertNotIn("QUOTED-CODE.md", report)
            self.assertIn("MISSING-ITEM.md", report)

    def test_thematic_breaks_are_not_list_items(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "Text.\n"
                "\n"
                "- - -\n"
                "\n"
                "    [dash](./DASH.md)\n"
                "\n"
                "* * *\n"
                "\n"
                "    [star](./STAR.md)\n"
                "\n"
                "- item\n"
                "\n"
                "      [item code](./ITEM-CODE.md)\n"
                "\n"
                "  [item prose](./MISSING-ITEM.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for example in ("DASH", "STAR", "ITEM-CODE"):
                self.assertNotIn("/%s.md" % example, report)
            self.assertIn("MISSING-ITEM.md", report)

    def test_code_span_does_not_cross_block_starts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "A literal ` delimiter.\n"
                "## Next section\n"
                "[after heading](./MISSING-HEADING.md)\n"
                "Use `code`.\n"
                "\n"
                "## Heading with ` tick\n"
                "[after tick](./MISSING-TICK.md) and `code`.\n"
                "\n"
                "Break ` open\n"
                "***\n"
                "[after break](./MISSING-BREAK.md) and `code`.\n"
                "\n"
                "Item ` open\n"
                "- [listed](./MISSING-LISTED.md) and `code`.\n"
                "\n"
                "A `multi-line\n"
                "[code](./CODE.md)` span.\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for prose in ("HEADING", "TICK", "BREAK", "LISTED"):
                self.assertIn("MISSING-%s.md" % prose, report)
            self.assertNotIn("/CODE.md", report)

    def test_indented_code_may_follow_heading_or_break(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "## Example\n"
                "    [example](./EXAMPLE-ONLY.md)\n"
                "\n"
                "***\n"
                "    [after break](./AFTER-BREAK.md)\n"
                "\n"
                "Paragraph\n"
                "    [lazy](./MISSING-LAZY.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertNotIn("EXAMPLE-ONLY.md", report)
            self.assertNotIn("AFTER-BREAK.md", report)
            self.assertIn("MISSING-LAZY.md", report)

    def test_code_span_stays_in_its_blockquote_paragraph(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "unmatched `\n"
                "> [quoted](./MISSING-QUOTED.md) `code`\n"
                "\n"
                "> unmatched `\n"
                ">\n"
                "> [split](./MISSING-SPLIT.md) `code`\n"
                "\n"
                "> A `multi-line\n"
                "> [code](./CODE.md)` span.\n"
                "\n"
                "> A lazy `span\n"
                "[lazy](./LAZY.md)` ends here.\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertIn("MISSING-QUOTED.md", report)
            self.assertIn("MISSING-SPLIT.md", report)
            self.assertNotIn("/CODE.md", report)
            self.assertNotIn("LAZY.md", report)

    def test_backticks_inside_comments_do_not_pair_with_code_spans(self) -> None:
        # Inline comments: the second one stays open across the paragraph's
        # lines, and none of the backticks inside them pairs with another.
        text = (
            "x <!-- ` --> y <!-- `\n"
            "cont `\n"
            "-->\n"
            "## 1. Visible heading\n"
        )
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(text),
            ((True, True), (True, False), (True, False), (True, True)),
        )
        self.assertEqual(
            CHECK_DOCS.markdown_searchable_text(text),
            "x " + " " * 10 + " y " + " " * 6 + "\n" + " " * 6 + "\n" + " " * 3 + "\n"
            + "## 1. Visible heading\n",
        )

        # A code span that crosses lines hides an opener that does not start a
        # line; one that starts a line is an HTML block, which ends the paragraph.
        code_span_across_lines = "`code\ny <!-- still code`\n## 1. Visible\n"
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(code_span_across_lines),
            ((True, True), (True, True), (True, True)),
        )

    def test_line_context_and_masking_agree_on_a_comment_in_a_list_item(self) -> None:
        # A lazy underline does not end the item's paragraph, so the comment goes
        # on to `-->`; an underline at the content column ends it first. Both scans
        # must decide alike, or filters that read the line context see marker
        # and heading lines that the masked text hides.
        text = "- a <!-- c\n--\nd -->\n## 1. Visible heading\n"
        self.assertEqual(
            CHECK_DOCS.markdown_line_context(text),
            ((True, True), (True, False), (True, False), (True, True)),
        )
        self.assertEqual(
            CHECK_DOCS.markdown_line_context("- a <!-- c\n  --\nd -->\n"),
            ((True, True),) * 3,
        )
        for source in (
            "- a <!-- c\n--\nd -->\n",
            "- a <!-- c\n  --\nd -->\n",
            "- a <!-- c\n=\nd -->\n",
            "1. a <!-- c\n  --\nd -->\n",
            "1. a <!-- c\n   --\nd -->\n",
            "> - a <!-- c\n> --\n> d -->\n",
            "> - a <!-- c\n>   --\n> d -->\n",
            "a <!-- c\n--\nd -->\n",
        ):
            with self.subTest(source=source):
                contexts = CHECK_DOCS.markdown_line_context(source)
                masked = CHECK_DOCS.markdown_searchable_text(source).splitlines()
                for original, context, line in zip(source.splitlines(), contexts, masked):
                    if not context[1] and original.strip():
                        self.assertFalse(line.strip(), original)

    def test_comment_opener_search_masks_each_code_span_once(self) -> None:
        lines = 200
        text = "x <!-- `note` --> `code` prose\n" * lines
        with patch.object(
            CHECK_DOCS, "mask_text_range", wraps=CHECK_DOCS.mask_text_range
        ) as mask_text_range:
            searchable = CHECK_DOCS.markdown_searchable_text(text)
        self.assertEqual(searchable, ("x " + " " * 15 + " `code` prose\n") * lines)
        # Comments are masked once each; code spans are paired, not re-masked.
        self.assertLessEqual(mask_text_range.call_count, 2 * lines)

    def test_list_relative_fence_masks_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "- outer\n"
                "  - inner\n"
                "    ~~~markdown\n"
                "    [example](./MISSING.md)\n"
                "    ~~~\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 0 links", "\n".join(notes))

    def test_relative_links_ignore_non_prose_and_all_uri_schemes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n")
            write(root, "docs/user guide.md", "# Guide\n")
            write(root, "docs/paren(guide).md", "# Parenthesized guide\n")
            write(
                root,
                "docs/SOURCE.md",
                "[target](./TARGET.md#manual-anchor)\n"
                "[angle](<./user guide.md>)\n"
                "[escaped-space](./user\\ guide.md)\n"
                "[parentheses](./paren(guide).md)\n"
                "[escaped-parentheses](./paren\\(guide\\).md)\n"
                "```markdown\n[fenced](./FENCED.md)\n```\n"
                "<!-- [commented](./COMMENTED.md) -->\n"
                "<!--\n[multiline](./MULTILINE.md)\n-->\n"
                "`[inline-code](./INLINE.md)`\n"
                "[upper](HTTPS://example.com/file.md)\n"
                "[ftp](ftp://example.com/file.md)\n"
                "[tel](tel:+12025550123)\n"
                "[protocol-relative](//example.com/file.md)\n"
                "\n"
                "    [indented-code](./INDENTED.md)\n"
                "\n"
                "- list item\n"
                "\n"
                "      [list-code](./LIST-CODE.md)\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 5 links", "\n".join(notes))

    def test_relative_link_with_optional_title_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/SOURCE.md", '[guide](./MISSING.md "Guide")\n')

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("MISSING.md", "\n".join(errors))

    def test_plain_text_link_fragments_are_not_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "README.md",
                "suffix](./MISSING.md)\n\\](./ALSO-MISSING.md)\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, notes)

            self.assertEqual(errors, [])
            self.assertIn("checked 0 links", "\n".join(notes))

    def test_reference_style_relative_link_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "[guide][api]\n\n[api]: ./MISSING.md \"Guide\"\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertIn("MISSING.md", "\n".join(errors))

    def test_template_folder_short_names_are_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/template/DESIGN_DOCS_GUIDE.md", "# Design\n## 3. Plan\n")
            write(root, "docs/template/changes/02-SPEC.md", "# Spec form\n## 1. Form\n")
            write(root, "docs/SOURCE.md", "DESIGN_DOCS_GUIDE §3, DESIGN_DOCS_GUIDE.md §3\n")
            errors, notes = [], []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 2", "\n".join(notes))

            write(root, "docs/SOURCE.md", "DESIGN_DOCS_GUIDE §9 and SPEC §7\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            # DESIGN_DOCS_GUIDE resolves into docs/template/; the SPEC copy template does not.
            self.assertEqual(len(errors), 2, errors)
            self.assertIn("DESIGN_DOCS_GUIDE §9 (section does not exist in docs/template/DESIGN_DOCS_GUIDE.md)", errors[1])

    def test_numbered_file_name_resolves_only_to_that_exact_name(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/00-PROJECT.md", "# Project\n## 8. Decisions\n")
            write(root, "docs/template/DESIGN.md", "# Design\n## 1. When\n")
            write(root, "docs/changes/x/01-CHANGE.md", "See 00-PROJECT.md §8.\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertEqual(errors, [])

            # The old name of a moved document must not resolve to its new file.
            write(root, "docs/changes/x/01-CHANGE.md", "See 01-DESIGN.md §1.\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("01-DESIGN.md §1 (document target does not exist)", "\n".join(errors))

    def test_change_forms_link_correctly_from_both_locations(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("00-PROJECT.md", "02-TODO.md", "REVIEW_ROUND.md", "template/DESIGN_DOCS_GUIDE.md"):
                write(root, "docs/" + name, "# Placeholder\n")
            for name in ("01-CHANGE.md", "01-INTENT.md", "02-SPEC.md", "03-PLAN.md"):
                text = change_form_source(name).read_text(encoding="utf-8")
                write(root, "docs/template/changes/" + name, text)
                write(root, "docs/changes/example/" + name, text)
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertEqual(errors, [])

    def test_long_term_design_template_links_correctly_from_both_locations(self) -> None:
        text = long_term_design_source().read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            # Create whatever the template links to, as seen from docs/template/, so
            # the test checks only that a copy in docs/designs/ resolves the same way.
            # Read the links the way check_relative_links does.
            searchable = CHECK_DOCS.markdown_searchable_text(text, mask_inline_code=True)
            destinations = CHECK_DOCS.markdown_link_destinations(searchable)
            destinations.extend(CHECK_DOCS.markdown_reference_destinations(text))
            for link in destinations:
                target = CHECK_DOCS.local_link_path(link)
                if target is None:
                    continue
                destination = (root / "docs/template" / target).resolve()
                if not destination.exists():
                    write(root, destination.relative_to(root.resolve()).as_posix(), "# Placeholder\n")
            write(root, "docs/template/LONG-TERM-DESIGN.md", text)
            write(root, "docs/designs/sample.md", text)
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertEqual(errors, [])

    def test_reference_style_section_link_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")

            for link in ("[policy][target]", "[target][]", "[target]"):
                write(
                    root,
                    "docs/SOURCE.md",
                    "%s §9\n\n[target]: ./TARGET.md\n" % link,
                )
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_section_refs(errors, [])
                self.assertIn("section does not exist", "\n".join(errors), link)

    def test_section_suffix_does_not_cross_paragraphs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                "[policy](./TARGET.md)\n\n§9\n"
                "`./TARGET.md`\n\n§9\n"
                "TARGET.md\n\n§9\n"
                "TARGET\n\n§9\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])

            self.assertEqual(errors, [])

    def test_section_references_ignore_fenced_and_commented_decoys(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                "TARGET §1\n"
                "```markdown\nTARGET §99\n```\n"
                "<!-- TARGET §98 -->\n"
                "<!--\nTARGET §97\n-->\n"
                "`TARGET §96`\n"
                "\n"
                "    MISSING.md §95\n"
                "\n"
                "- list item\n"
                "\n"
                "      MISSING.md §94\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 1", "\n".join(notes))

    def test_section_link_with_optional_title_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                '[policy](./TARGET.md "Guide") §9\n',
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("section does not exist", "\n".join(errors))

    def test_numbered_headings_ignore_fenced_and_commented_decoys(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "TARGET.md"
            path.write_text(
                "# Target\n"
                "## 1. Visible\n"
                "  ## 4. Indented visible\n"
                "```text\n## 2. Fenced decoy\n```\n"
                "<!--\n## 3. Commented decoy\n-->\n",
                encoding="utf-8",
            )

            self.assertEqual(CHECK_DOCS.numbered_headings(path), {"1", "4"})

    def test_all_unordered_list_markers_are_invariant_bullets(self) -> None:
        source = """# Review
## 6. Invariants
<!-- template-section:project-invariants -->

* **Rule A:** source
"""
        copy = """# Bugbot
## Invariants
<!-- template-section:project-invariants -->

+ **Rule B:** copy
"""
        source_bullets = CHECK_DOCS.section_bullets(
            source, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
        )
        copy_bullets = CHECK_DOCS.section_bullets(
            copy, CHECK_DOCS.PROJECT_INVARIANTS_MARKER
        )
        self.assertEqual(source_bullets, ["* **Rule A:** source"])
        self.assertEqual(copy_bullets, ["+ **Rule B:** copy"])
        self.assertNotEqual(source_bullets, copy_bullets)

    def test_release_history_marker_controls_section_reference_cutoff(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            guide = """# Guide
## 1. Current guidance

## 2. Localized history heading
<!-- template-section:release-history -->

`docs/REMOVED.md` §99
"""
            write(root, "docs/template/TEMPLATE_GUIDE.md", guide)

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertEqual(errors, [])

            for invalid in (
                guide.replace("<!-- template-section:release-history -->\n", ""),
                guide.replace(
                    "<!-- template-section:release-history -->",
                    "translated guidance\n<!-- template-section:release-history -->",
                ),
            ):
                write(root, "docs/template/TEMPLATE_GUIDE.md", invalid)
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_section_refs(errors, [])
                self.assertTrue(errors)
                self.assertIn("template-section:release-history", "\n".join(errors))

    def test_history_translation_skips_section_refs_after_its_marker(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            history = (
                "# Releases\n\n<!-- template-section:release-history -->\n\n"
                "`docs/REMOVED.md` §99\n"
            )
            write(root, "CHANGELOG.md", history)
            write(root, "CHANGELOG.ko.md", history)

            def errors_with(translations: tuple) -> list:
                errors: list = []
                with patch.object(CHECK_DOCS, "ROOT", root), patch.object(
                    CHECK_DOCS, "HISTORY_PATH", "CHANGELOG.md"
                ), patch.object(CHECK_DOCS, "HISTORY_TRANSLATIONS", translations):
                    CHECK_DOCS.check_section_refs(errors, [])
                return errors

            self.assertIn("CHANGELOG.ko.md: docs/REMOVED.md §99", "\n".join(errors_with(())))
            self.assertEqual(errors_with(("CHANGELOG.ko.md",)), [])
            self.assertEqual(errors_with(("CHANGELOG.ko.md", "MISSING.md")), [])

            write(root, "CHANGELOG.ko.md", history.replace(
                "<!-- template-section:release-history -->\n\n", ""
            ))
            errors = "\n".join(errors_with(("CHANGELOG.ko.md",)))
            self.assertIn("CHANGELOG.ko.md: marker", errors)
            self.assertIn("CHANGELOG.ko.md: docs/REMOVED.md §99", errors)

    def test_current_version_heading_must_be_inside_marked_history(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Docs\n\n- **Template version:** 1.2.3\n",
            )
            write(
                root,
                "docs/template/TEMPLATE_GUIDE.md",
                "# Guide\n\n"
                "- **Template version:** 1.2.3\n\n"
                "### v1.2.3 — unrelated heading\n\n"
                "## History\n"
                "<!-- template-section:release-history -->\n\n"
                "```markdown\n### v1.2.3 — fenced decoy\n```\n"
                "<!-- ### v1.2.3 — commented decoy -->\n"
                "### v1.2.30 — prefix collision\n"
                "### v1.2.2 — previous release\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, [])

            self.assertIn(
                "Current version is absent from docs/template/TEMPLATE_GUIDE.md history: 1.2.3",
                errors,
            )

    def test_alternate_history_path_accepts_linked_level_two_heading(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Docs\n\n- **Template version:** 1.2.3\n",
            )
            write(
                root,
                "docs/template/TEMPLATE_GUIDE.md",
                "# Guide\n\n- **Template version:** 1.2.3\n",
            )
            write(
                root,
                "CHANGELOG.md",
                "# Releases\n\n"
                "<!-- template-section:release-history -->\n\n"
                "## [v1.2.3](https://example.com/releases/v1.2.3) — Current\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root), patch.object(
                CHECK_DOCS, "HISTORY_PATH", "CHANGELOG.md"
            ):
                CHECK_DOCS.check_versions(errors, notes)

            self.assertEqual(errors, [])
            self.assertIn(
                "Current version is present in revision history: 1.2.3", notes
            )

    def test_template_version_ignores_fenced_and_commented_decoys(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "DOC.md"
            path.write_text(
                "# Guide\n"
                "```markdown\n- **Template version:** 9.9.9\n```\n"
                "<!-- - **Template version:** 9.9.9 -->\n",
                encoding="utf-8",
            )
            with patch.object(CHECK_DOCS, "ROOT", root):
                self.assertIsNone(CHECK_DOCS.read_template_version(path))

    def test_duplicate_template_version_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Guide\n"
                "- **Template version:** 1.0.0\n"
                "- **Template version:** 0.9.0\n",
            )
            write(
                root,
                "docs/template/TEMPLATE_GUIDE.md",
                "# Template\n"
                "- **Template version:** 1.0.0\n\n"
                "## History\n"
                "<!-- template-section:release-history -->\n\n"
                "### v1.0.0\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, [])
            self.assertIn("exactly once", "\n".join(errors))

    def test_template_guide_is_omitted_only_when_the_path_is_absent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Guide\n- **Template version:** 1.0.0\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("TEMPLATE_GUIDE.md omitted (allowed)", "\n".join(notes))

    def test_template_guide_cannot_be_an_external_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Guide\n- **Template version:** 1.0.0\n",
            )
            external = Path(outside) / "TEMPLATE_GUIDE.md"
            external.write_text(
                "# Guide\n- **Template version:** 1.0.0\n",
                encoding="utf-8",
            )
            self.symlink_or_skip(root / "docs/template/TEMPLATE_GUIDE.md", external)
            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, notes)
            self.assertEqual(errors, ["docs/template/TEMPLATE_GUIDE.md escapes artifact root"])
            self.assertNotIn("omitted", "\n".join(notes))

    def test_template_guide_must_be_a_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Guide\n- **Template version:** 1.0.0\n",
            )
            (root / "docs/template/TEMPLATE_GUIDE.md").mkdir()
            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, notes)
            self.assertEqual(errors, ["docs/template/TEMPLATE_GUIDE.md is not a file"])
            self.assertNotIn("omitted", "\n".join(notes))

    def test_deep_section_reference_is_not_truncated(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (docs / "TARGET.md").write_text(
                "# Target\n## 1.2 Existing\n", encoding="utf-8"
            )
            (docs / "SOURCE.md").write_text(
                "[target](./TARGET.md) §1.2.99\n", encoding="utf-8"
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertTrue(errors)
            self.assertIn("§1.2.99", "\n".join(errors))

    def section_errors(self, source: str, target: str = "# Target\n## 1. One\n## 2. Two\n"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", target)
            write(root, "docs/SOURCE.md", source)
            errors, notes = [], []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, notes)
            return "\n".join(errors), "\n".join(notes)

    def test_every_section_in_a_joined_reference_is_checked(self) -> None:
        # The first number was always checked; later ones were skipped or cut short.
        for joined in (
            "§1·§99", "§1 and §99", "§1, §99", "§1, §2, and §99", "§1–§99",
            "§1-§99", "§1 to §99", "§1·§2·§99",
        ):
            with self.subTest(joined=joined):
                errors, _ = self.section_errors("[t](./TARGET.md) %s\n" % joined)
                self.assertIn("TARGET.md §99 (section does not exist", errors)
        errors, _ = self.section_errors(
            "[t](./TARGET.md) §1·§2.1.7\n", "# T\n## 1. One\n## 2.1 Sub\n"
        )
        self.assertIn("§2.1.7", errors)

    def test_joined_section_reference_with_valid_sections_passes_and_counts_each(self) -> None:
        errors, notes = self.section_errors(
            "[t](./TARGET.md) §1·§2, `TARGET.md` §1 and §2, TARGET.md §1–§2\n"
        )
        self.assertEqual(errors, "")
        self.assertIn("checked 6", notes)

    def test_section_connectors_do_not_swallow_prose(self) -> None:
        # A connector continues a reference only when the next item has its own `§`.
        errors, notes = self.section_errors(
            "[t](./TARGET.md) §1 and the rest, §1, then 99, §2 to the end, §1-based, §2 or §99\n"
        )
        self.assertEqual(errors, "")
        self.assertIn("checked 1", notes)

    def test_connector_spacing_follows_the_documented_forms(self) -> None:
        # `and`/`to`: one space each side; a comma: one space after, none before;
        # `·` and a dash: at most one space each side.
        for joined in ("§1, §99", "§1 and §99", "§1 to §99", "§1 · §99", "§1 – §99", "§1·§99"):
            with self.subTest(joined=joined):
                errors, _ = self.section_errors("[t](./TARGET.md) %s\n" % joined)
                self.assertIn("§99 (section does not exist", errors)
        for joined in ("§1 , §99", "§1,  §99", "§1  and §99", "§1 and  §99"):
            with self.subTest(joined=joined):
                errors, _ = self.section_errors("[t](./TARGET.md) %s\n" % joined)
                self.assertEqual(errors, "")

    def test_path_in_a_longer_code_span_is_not_a_section_reference(self) -> None:
        # Only a code span that is exactly the path counts; example text that
        # quotes one inside a longer span does not.
        for source in (
            "`` example `TARGET.md` §1 and §99 ``\n",
            "```md\n`TARGET.md` §99\n```\n",
            "`` `TARGET.md` §99 ``\n",
        ):
            with self.subTest(source=source):
                errors, _ = self.section_errors(source)
                self.assertEqual(errors, "")
        errors, _ = self.section_errors("see `TARGET.md` §1 and §99\n")
        self.assertIn("§99 (section does not exist", errors)

    def test_path_in_a_code_span_with_several_backticks_is_a_reference(self) -> None:
        # A code span that is exactly the path counts whatever its delimiter
        # length; delimiters of different lengths do not make a span.
        for source in (
            "``TARGET.md`` §99\n",
            "see ```TARGET.md``` §1 and §99\n",
        ):
            with self.subTest(source=source):
                errors, _ = self.section_errors(source)
                self.assertIn("§99 (section does not exist", errors)
        errors, _ = self.section_errors("``TARGET.md` §99\n")
        self.assertEqual(errors, "")

    def test_joined_section_reference_stops_before_the_next_reference(self) -> None:
        # Masked inline code is blank, so a connector must not reach over it:
        # `OTHER.md` §9 belongs to OTHER.md, not to TARGET.md.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# T\n## 1. One\n")
            write(root, "docs/OTHER.md", "# O\n## 9. Nine\n")
            for source in (
                "[t](./TARGET.md) §1, `OTHER.md` §9\n",
                "[t](./TARGET.md) §1 and `OTHER.md` §9\n",
                "TARGET.md §1, `OTHER.md` §9\n",
                "TARGET.md §1 <!-- x --> §9\n",
            ):
                write(root, "docs/SOURCE.md", source)
                errors, notes = [], []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_section_refs(errors, notes)
                self.assertEqual(errors, [], source)

    def test_missing_explicit_section_path_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (docs / "SOURCE.md").write_text(
                "`docs/MISSING.md` §9\n", encoding="utf-8"
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertTrue(errors)
            self.assertIn("document target does not exist", "\n".join(errors))
            self.assertEqual(
                "\n".join(errors).count("document target does not exist"), 1
            )

    def test_missing_explicit_section_name_with_md_suffix_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/SOURCE.md", "MISSING.md §9\n")

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("document target does not exist", "\n".join(errors))

    def test_explicit_section_filename_accepts_case_and_hyphens(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for filename in ("security-policy.md", "SECURITY-POLICY.md"):
                write(root, "docs/SOURCE.md", "%s §9\n" % filename)
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_section_refs(errors, [])
                self.assertIn(
                    "document target does not exist", "\n".join(errors), filename
                )

    def test_inline_link_parts_may_follow_one_line_break(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "[destination](\n./MISSING-DESTINATION.md)\n\n"
                "[title](./MISSING-TITLE.md\n\"Title\")\n\n"
                "[split title](./MISSING-SPLIT.md \"First\nsecond\")\n\n"
                "[paragraph](\n\n./NOT-A-LINK.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertIn("MISSING-DESTINATION.md", report)
            self.assertIn("MISSING-TITLE.md", report)
            self.assertIn("MISSING-SPLIT.md", report)
            self.assertNotIn("NOT-A-LINK.md", report)

    def test_unbalanced_destination_parenthesis_does_not_hide_later_links(self) -> None:
        # The failed destination scan used to resume at its stopping point,
        # which skipped every link and section reference after it.
        for source, missing in (
            ("[a](https://en.wikipedia.org/wiki/Foo_(bar\n\nMore [b](./MISSING-B.md).\n",
             "MISSING-B.md"),
            ("[a](x([b](./MISSING-C.md)\n", "MISSING-C.md"),
        ):
            with self.subTest(source=source), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                write(root, "docs/SOURCE.md", source)
                errors = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_relative_links(errors, [])
                self.assertIn(missing, "\n".join(errors))

    def test_destination_with_a_space_inside_parentheses_is_not_a_link(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/SOURCE.md", "[x](a(b c).md)\n")
            errors, notes = [], []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 0 links", "\n".join(notes))

    def test_angle_destination_ends_at_an_unescaped_opening_bracket(self) -> None:
        # CommonMark: `<...>` holds no unescaped `<`, so `[a](<x<y>)` is not a link.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/SOURCE.md", "[a](<x<y>) [b](<./MISSING-D.md>)\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
        self.assertNotIn("x<y", report)
        self.assertIn("MISSING-D.md", report)

    def test_unbalanced_destinations_are_scanned_in_linear_time(self) -> None:
        for text in ("[a](b" * 12000, "[a](<" * 12000):
            started = time.monotonic()
            self.assertEqual(CHECK_DOCS.markdown_inline_links(text), [])
            self.assertLess(time.monotonic() - started, 5)

    def link_report(self, source: str) -> str:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/SOURCE.md", source)
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            return "\n".join(errors)

    def report_names(self, source: str) -> set:
        return set(re.findall(r"(?:MISSING|HIDDEN)-\w+", self.link_report(source)))

    def test_lazy_continuation_keeps_its_list_item_open(self) -> None:
        # `lazy` continues the item's paragraph, so the item stays open and the
        # line after the blank is a paragraph in it, not indented code.
        self.assertEqual(
            self.report_names("- item\nlazy\n\n    [x](./MISSING-A.md)\n"),
            {"MISSING-A"},
        )
        # With no lazy line the same line is code.
        self.assertEqual(
            self.report_names("- item\n\n\n        [x](./HIDDEN-B.md)\n"), set()
        )

    def test_an_indented_line_right_after_a_block_end_is_code(self) -> None:
        # Nothing is left to continue after a fence, an HTML block or a comment.
        for source in (
            "```\ncode\n```\n    [x](./HIDDEN-1.md)\n",
            "~~~\ncode\n~~~\n    [x](./HIDDEN-2.md)\n",
            "<pre>\nx\n</pre>\n    [x](./HIDDEN-3.md)\n",
            "<!-- c -->\n    [x](./HIDDEN-4.md)\n",
            # A container that ends takes its unclosed fence or HTML block with it.
            "> ```\n> code\n    [x](./HIDDEN-6.md)\n",
            "> <pre>\n> x\n    [x](./HIDDEN-7.md)\n",
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), set())
        # Paragraph text is continued instead.
        self.assertEqual(
            self.report_names("text\n    [x](./MISSING-5.md)\n"), {"MISSING-5"}
        )

    def test_a_definition_cannot_interrupt_a_paragraph(self) -> None:
        for source, names in (
            ("text\n[a]: ./HIDDEN-1.md\n\n[a]\n", set()),
            ("> text\n[a]: ./HIDDEN-2.md\n\n[a]\n", set()),
            ("- text\n  [a]: ./HIDDEN-3.md\n", set()),
            ("text\n\n[a]: ./MISSING-4.md\n", {"MISSING-4"}),
            ("[a]: ./MISSING-5.md\n[b]: ./MISSING-6.md\n", {"MISSING-5", "MISSING-6"}),
            # A blockquote start ends the paragraph, so the definition opens one.
            ("text\n> [a]: ./MISSING-7.md\n", {"MISSING-7"}),
            ("- [a]: ./MISSING-8.md\n", {"MISSING-8"}),
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), names)

    def test_a_line_masked_to_blank_still_belongs_to_its_paragraph(self) -> None:
        # Inline code and a comment inside a paragraph are masked to blanks, but
        # the line is still paragraph text, so a definition after it stays text.
        # A comment that starts a line is an HTML block, so a definition after it
        # is a definition.
        for source, names in (
            ("Intro\n`TARGET`\n[a]: ./HIDDEN-1.md\n\n[a]\n", set()),
            ("text `a\nb`\n[a]: ./HIDDEN-2.md\n\n[a]\n", set()),
            ("text <!--\nc\n-->\n[a]: ./HIDDEN-3.md\n\n[a]\n", set()),
            ("Intro\n<!-- c -->\n[a]: ./MISSING-4.md\n\n[a]\n", {"MISSING-4"}),
            ("Intro\n<!-- c\nd -->\n[a]: ./MISSING-5.md\n\n[a]\n", {"MISSING-5"}),
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), names)

    def test_a_lone_tag_line_does_not_open_a_paragraph(self) -> None:
        # `<b>` alone on a line starts an HTML block, not a paragraph. A container
        # ends it, and the definition after it is a definition; after paragraph
        # text the same tag continues the paragraph and the definition stays text.
        for source, names in (
            ("> <b>\n[a]: ./MISSING-1.md\n", {"MISSING-1"}),
            ("- <b>\n[a]: ./MISSING-2.md\n", {"MISSING-2"}),
            ("<br />\n\n[a]: ./MISSING-3.md\n", {"MISSING-3"}),
            ("text\n<b>\n[a]: ./HIDDEN-4.md\n", set()),
            ("<b> text\n[a]: ./HIDDEN-5.md\n", set()),
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), names)

    def test_block_starts_end_the_paragraph_a_code_span_lives_in(self) -> None:
        # A fence, a heading, an HTML block or a comment that starts a line
        # closes the paragraph, so a backtick before it never pairs with one after.
        for source in (
            "`a\n```\ncode\n```\nb` [x](./MISSING-1.md)\n",
            "`a\n<div>\n\nb` [x](./MISSING-2.md)\n",
            "`a\n===\nb [x](./MISSING-3.md)` z\n",
            "`a\n<!-- c -->\n\nb` [x](./MISSING-4.md)\n",
            "`a\n--\nb [x](./MISSING-5.md)` z\n",
            "`a\n-\nb [x](./MISSING-6.md)` z\n",
        ):
            with self.subTest(source=source):
                self.assertEqual(
                    self.report_names(source), {re.search(r"MISSING-\d", source).group()}
                )

    def test_a_lazy_line_is_not_a_setext_underline(self) -> None:
        # An underline must sit in its paragraph's own container; without the `>`
        # it is lazy text. A thematic break still interrupts and ends the quote.
        for source, names in (
            ("> `a\n===\nb [x](./HIDDEN-1.md)` z\n", set()),
            ("> `a\n--\nb [x](./HIDDEN-2.md)` z\n", set()),
            ("> `a\n---\nb [x](./MISSING-3.md)` z\n", {"MISSING-3"}),
            ("> `a\n> ===\nb [x](./MISSING-4.md)` z\n", {"MISSING-4"}),
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), names)

    def test_an_underline_less_indented_than_its_item_is_a_lazy_line(self) -> None:
        # Inside a list item an underline belongs to the item only when it is
        # indented to the item's content column; less is lazy text and ends
        # nothing, so the code span or comment goes on and hides the link. Markers
        # nested on one line count as the first marker only.
        for source in (
            "- `a\n--\nb [x](./HIDDEN-1.md)` z\n",
            "- `a\n=\nb [x](./HIDDEN-2.md)` z\n",
            "- `a\n --\nb [x](./HIDDEN-3.md)` z\n",
            "1. `a\n  --\nb [x](./HIDDEN-4.md)` z\n",
            "> - `a\n> --\n> b [x](./HIDDEN-6.md)` z\n",
            "- a <!-- c [x](./HIDDEN-7.md)\n--\nd -->\n",
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), set())
        # At the content column it is an underline, and a bare `-` starts a
        # sibling item, so the paragraph ends and the link is read.
        for source, name in (
            ("- `a\n  --\nb [x](./MISSING-8.md)` z\n", "MISSING-8"),
            ("1. `a\n   --\nb [x](./MISSING-9.md)` z\n", "MISSING-9"),
            ("- - `a\n    --\nb [x](./MISSING-10.md)` z\n", "MISSING-10"),
            ("- `a\n-\nb [x](./MISSING-11.md)` z\n", "MISSING-11"),
            ("> - `a\n>   --\n> b [x](./MISSING-12.md)` z\n", "MISSING-12"),
            ("- a <!-- c [x](./MISSING-13.md)\n  --\nd -->\n", "MISSING-13"),
        ):
            with self.subTest(source=source):
                self.assertEqual(self.report_names(source), {name})

    def test_a_comment_that_starts_a_line_ends_an_open_code_span(self) -> None:
        # `<!--` at the start of a line is an HTML block that interrupts the
        # paragraph, so it hides the rest of the document when never closed.
        self.assertEqual(
            self.report_names("`code\n<!-- still code`\n[x](./HIDDEN-1.md)\n"), set()
        )
        self.assertEqual(
            self.report_names("`code\n<!-- still code`\n-->\n[x](./MISSING-2.md)\n"),
            {"MISSING-2"},
        )
        # Not at the start of a line, a code span still hides the opener.
        self.assertEqual(
            self.report_names("x `code\ny <!-- still code`\n[x](./MISSING-3.md)\n"),
            {"MISSING-3"},
        )

    def test_unclosed_inline_comment_does_not_hide_the_rest(self) -> None:
        # `<!--` inside a paragraph is a comment only if `-->` closes it there.
        for source, missing in (
            ("Write <!-- to open a comment.\n\n[x](./MISSING-1.md)\n", "MISSING-1.md"),
            ("Write <!-- open\n# Heading\n\n[x](./MISSING-2.md)\n", "MISSING-2.md"),
            ("A <!--> B\n\n[x](./MISSING-3.md)\n", "MISSING-3.md"),
            ("A <!---> B [x](./MISSING-4.md)\n", "MISSING-4.md"),
        ):
            with self.subTest(source=source):
                self.assertIn(missing, self.link_report(source))

    def test_inline_comment_hides_links_until_its_closing_marker(self) -> None:
        report = self.link_report(
            "Text <!-- start\n[x](./HIDDEN.md)\nend --> [y](./MISSING-Y.md)\n"
        )
        self.assertNotIn("HIDDEN.md", report)
        self.assertIn("MISSING-Y.md", report)

    def test_comment_block_in_a_container_ends_with_the_container(self) -> None:
        for source, hidden, missing in (
            ("> <!-- never closed\n> [h](./HIDDEN-Q.md)\n\n[x](./MISSING-Q.md)\n",
             "HIDDEN-Q.md", "MISSING-Q.md"),
            ("- <!-- never closed\n  [h](./HIDDEN-L.md)\n\n[x](./MISSING-L.md)\n",
             "HIDDEN-L.md", "MISSING-L.md"),
            ("<!--\n[h](./HIDDEN-B.md)\n\n[h2](./HIDDEN-B2.md)\n-->\n[x](./MISSING-B.md)\n",
             "HIDDEN-B", "MISSING-B.md"),
        ):
            with self.subTest(source=source):
                report = self.link_report(source)
                self.assertNotIn(hidden, report)
                self.assertIn(missing, report)

    def test_unclosed_comment_openers_are_scanned_in_linear_time(self) -> None:
        # Every opener finds the same closer past the paragraph's end; the
        # paragraph is walked once, not once per opener.
        text = "text <!--\n" * 12000 + "\n-->\n"
        started = time.monotonic()
        searchable = CHECK_DOCS.markdown_searchable_text(text)
        self.assertLess(time.monotonic() - started, 5)
        self.assertEqual(searchable, text)

    def test_a_line_that_starts_with_a_comment_is_one_html_block(self) -> None:
        # The line holding `-->` belongs to the block, so nothing after it is a link.
        report = self.link_report(
            "<!-- c --> [l](./HIDDEN-1.md)\n\n"
            "> <!-- c --> [l](./HIDDEN-2.md)\n\n"
            "- <!-- c --> [l](./HIDDEN-3.md)\n\n"
            "<!--\nnote\n--> [l](./HIDDEN-4.md)\n\n"
            "text <!-- c --> [l](./MISSING-INLINE.md)\n"
        )
        self.assertNotIn("HIDDEN", report)
        self.assertIn("MISSING-INLINE.md", report)

    def test_root_relative_urls_are_not_file_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "[site](/docs/start)\n[absolute](/MISSING.md)\n",
            )

            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, notes)
            self.assertEqual(errors, [])
            self.assertIn("checked 0 links", "\n".join(notes))

    def test_raw_html_blocks_are_not_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "<pre>\n[pre](./MISSING-PRE.md)\n\n[still pre](./MISSING-PRE-2.md)\n</pre>\n"
                "<SCRIPT type=\"text/plain\">[script](./MISSING-SCRIPT.md)</script>\n"
                "[after raw](./MISSING-AFTER-RAW.md)\n\n"
                "<div>\n[div](./MISSING-DIV.md)\n\n"
                "[after block](./MISSING-AFTER-BLOCK.md)\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for hidden in ("PRE.md", "PRE-2.md", "SCRIPT.md", "DIV.md"):
                self.assertNotIn("MISSING-" + hidden, report)
            self.assertIn("MISSING-AFTER-RAW.md", report)
            self.assertIn("MISSING-AFTER-BLOCK.md", report)

    def test_reference_definition_allows_only_an_optional_title(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "[prose]: ./NOT-A-DEFINITION.md trailing prose\n\n"
                "[glued]: <./NOT-A-DEFINITION-2.md>trailing\n\n"
                "[title]: ./MISSING-TITLE.md \"Title\"\n"
                "[angle]: <./MISSING-ANGLE.md> 'Title'\n"
                "[paren]: ./MISSING-PAREN.md (Title)  \n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertNotIn("NOT-A-DEFINITION", report)
            for missing in ("MISSING-TITLE.md", "MISSING-ANGLE.md", "MISSING-PAREN.md"):
                self.assertIn(missing, report)

    def test_reference_definition_label_ends_at_unescaped_bracket(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "[escaped\\]: ./NOT-A-DEFINITION.md\n\n"
                "[backslash\\\\]: ./MISSING-BACKSLASH.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertNotIn("NOT-A-DEFINITION", report)
            self.assertIn("MISSING-BACKSLASH.md", report)

    def test_reference_definition_scan_stays_linear(self) -> None:
        # Overlapping escape alternatives took seconds on this one line.
        line = "[" + "\\a" * 26 + "\n"
        started = time.perf_counter()
        self.assertEqual(CHECK_DOCS.markdown_reference_definitions(line), [])
        self.assertLess(time.perf_counter() - started, 1.0)

    def test_blockquoted_reference_definition_link_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "> [guide]: ./MISSING.md\n\n"
                "> > [nested]: ./MISSING-NESTED.md\n\n"
                "> ```\n"
                "> [decoy]: ./NOT-CHECKED.md\n"
                "> ```\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for missing in ("MISSING.md", "MISSING-NESTED.md"):
                self.assertIn(missing, report)
            self.assertNotIn("NOT-CHECKED.md", report)

    def test_blockquoted_reference_definition_section_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                "[policy][target] §9\n\n> [target]: ./TARGET.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("section does not exist", "\n".join(errors))

    def test_list_item_reference_definition_link_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "- [item]: ./MISSING-ITEM.md\n"
                "- parent\n"
                "  - [nested]: ./MISSING-NESTED.md\n\n"
                "10. wide\n\n"
                "    [wide]: ./MISSING-WIDE.md\n\n"
                "> - [quoted]: ./MISSING-QUOTED.md\n\n"
                "- ```\n"
                "  [fence]: ./NOT-CHECKED-FENCE.md\n"
                "  ```\n"
                "- code\n\n"
                "      [code]: ./NOT-CHECKED-CODE.md\n\n"
                "-     [spaced]: ./NOT-CHECKED-SPACED.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            for missing in (
                "MISSING-ITEM.md",
                "MISSING-NESTED.md",
                "MISSING-WIDE.md",
                "MISSING-QUOTED.md",
            ):
                self.assertIn(missing, report)
            for decoy in (
                "NOT-CHECKED-FENCE.md",
                "NOT-CHECKED-CODE.md",
                "NOT-CHECKED-SPACED.md",
            ):
                self.assertNotIn(decoy, report)

    def test_list_item_reference_definition_section_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                "[policy][target] §9\n\n- [target]: ./TARGET.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("section does not exist", "\n".join(errors))

    def test_list_reference_definitions_follow_fenced_list_markers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "docs/SOURCE.md",
                "- item\n"
                "```\n"
                "example\n"
                "```\n"
                "    [after]: ./NOT-A-DEFINITION.md\n\n"
                "10. ```\n"
                "    example\n"
                "    ```\n"
                "    [wide]: ./MISSING-AFTER-FENCE.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertNotIn("NOT-A-DEFINITION.md", report)
            self.assertIn("MISSING-AFTER-FENCE.md", report)

    def test_list_reference_definitions_survive_masked_line_breaks(self) -> None:
        # Masking turns these line breaks into spaces inside code.
        text = (
            "```\n\x0c\n```\n"
            "`a b`\n"
            "- [item]: ./MISSING-AFTER-BREAKS.md\n"
        )
        self.assertEqual(
            CHECK_DOCS.markdown_reference_destinations(text),
            ["./MISSING-AFTER-BREAKS.md"],
        )

    def test_list_reference_definitions_do_not_interrupt_paragraphs(self) -> None:
        cases = {
            "- item\n    [a]: ./a.md\n": [],
            "10. [a]: ./a.md\n    [b]: ./b.md\n": ["./a.md", "./b.md"],
            "- item\n\n    [a]: ./a.md\n": ["./a.md"],
            # These markers cannot interrupt a paragraph, so they are text.
            "text\n2. [a]: ./a.md\n": [],
            "text\n- \n    [a]: ./a.md\n": [],
            "text\n2. text\n    - [a]: ./a.md\n": [],
            "text\n10. ```\n10. [a]: ./a.md\n": [],
        }
        for text, destinations in cases.items():
            with self.subTest(text=text):
                self.assertEqual(
                    CHECK_DOCS.markdown_reference_destinations(text), destinations
                )

    def test_list_item_content_follows_commonmark_indentation(self) -> None:
        cases = {
            # Four columns past the content, a marker continues the line above.
            "- ## Example\n      - [a]: ./a.md\n": [],
            "- item\n      - [a]: ./a.md\n": [],
            "-    [a]: ./a.md\n    - [b]: ./b.md\n": ["./a.md"],
            # Without content or before indented code, content starts one
            # column after the marker.
            "-     example\n\n      [a]: ./a.md\n": [],
            "-   \n      [a]: ./a.md\n": [],
            "10. \n    [a]: ./a.md\n": ["./a.md"],
            # An item can begin with at most one blank line.
            "- \n\n    [a]: ./a.md\n": [],
        }
        for text, destinations in cases.items():
            with self.subTest(text=text):
                self.assertEqual(
                    CHECK_DOCS.markdown_reference_destinations(text), destinations
                )

    def test_list_item_code_masks_links(self) -> None:
        cases = {
            "MARKER-CODE": "-     code\n      [x](./MISSING-MARKER-CODE.md)\n",
            "CONTINUED": "- item\n      - b\n\n          [x](./MISSING-CONTINUED.md)\n",
            "EMPTY": "- \n\n    [x](./MISSING-EMPTY.md)\n",
            "EMPTY-FENCE": "- \n\n  ```\n[x](./MISSING-EMPTY-FENCE.md)\n```\n",
            "INNER": "   - [a]: ./a.md\n\n    - [x](./MISSING-INNER.md)\n",
            "QUOTE": "- a\n\n>     code\n\n  ```\n[x](./MISSING-QUOTE.md)\n```\n",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, text in cases.items():
                write(root, "docs/%s.md" % name, text)
            write(root, "docs/CONTROL.md", "- [x](./MISSING-CONTROL.md)\n")

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            report = "\n".join(errors)
            self.assertIn("MISSING-CONTROL.md", report)
            for name in cases:
                with self.subTest(name=name):
                    self.assertNotIn("MISSING-%s.md" % name, report)

    def test_list_paragraph_text_does_not_shadow_section_target(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/TARGET.md", "# Target\n## 1. Existing\n")
            write(
                root,
                "docs/SOURCE.md",
                "[policy][target] §1\n\n"
                "- item\n"
                "    [target]: ./MISSING.md\n\n"
                "[target]: ./TARGET.md\n",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertEqual(errors, [])

    def test_template_version_compares_complete_values(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            history = (
                "## History\n"
                "<!-- template-section:release-history -->\n\n"
                "### %s — pending changes\n"
            )
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Docs\n\n- **Template version:** 미릴리스 (tag 없음)\n",
            )
            write(
                root,
                "docs/template/TEMPLATE_GUIDE.md",
                "# Guide\n\n- **Template version:** 미릴리스 (최근 tag: v1.2)\n\n"
                + history % "미릴리스 (최근 tag: v1.2)",
            )
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_versions(errors, [])
            self.assertIn("Template versions differ", "\n".join(errors))

            for value, heading in (
                ("미릴리스 (최근 tag: v1.2)", "미릴리스 (최근 tag: v1.2)"),
                ("Unreleased (latest tag: v1.2)", "Unreleased (Latest Tag: v1.2)"),
            ):
                write(
                    root,
                    "docs/template/DOCS_GUIDE.md",
                    "# Docs\n\n- **Template version:** %s\n" % value,
                )
                write(
                    root,
                    "docs/template/TEMPLATE_GUIDE.md",
                    "# Guide\n\n- **Template version:** %s\n\n" % value
                    + history % heading,
                )
                errors = []
                notes = []
                with patch.object(CHECK_DOCS, "ROOT", root):
                    CHECK_DOCS.check_versions(errors, notes)
                self.assertEqual(errors, [], value)
                self.assertIn("Template versions match: %s" % value, notes)

    def test_ambiguous_document_short_name_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "docs/00-POLICY.md", "# Policy\n## 9. Numbered\n")
            write(root, "docs/POLICY.md", "# Policy\n## 1. Plain\n")
            write(root, "docs/SOURCE.md", "POLICY §9\n")

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertIn("ambiguous document name", "\n".join(errors))

            write(root, "docs/SOURCE.md", "`docs/00-POLICY.md` §9\n00-POLICY.md §9\n")
            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_section_refs(errors, [])
            self.assertEqual(errors, [])

    def test_optional_contract_files_cannot_escape(self) -> None:
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            write(root, "AGENTS.md", "# Project\n")
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(root, "docs/REVIEW.md", "# Review\n")
            external = Path(outside) / "external.md"
            external.write_text("@../docs/REVIEW.md\n", encoding="utf-8")

            (root / ".omp").mkdir()
            self.symlink_or_skip(root / ".omp/WATCHDOG.md", external)
            (root / ".cursor").mkdir()
            self.symlink_or_skip(root / ".cursor/BUGBOT.md", external)
            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_imports(errors, notes)
                CHECK_DOCS.check_invariants(errors, notes)
            report = "\n".join(errors)
            self.assertIn(".omp/WATCHDOG.md escapes artifact root", report)
            self.assertIn(".cursor/BUGBOT.md escapes artifact root", report)
            self.assertNotIn("omitted", "\n".join(notes))

    def test_optional_contract_paths_must_be_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "AGENTS.md", "# Project\n")
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(root, "docs/REVIEW.md", "# Review\n")

            (root / ".omp").mkdir()
            (root / ".omp/WATCHDOG.md").mkdir()
            (root / ".cursor").mkdir()
            errors = []
            notes = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_imports(errors, notes)
                CHECK_DOCS.check_invariants(errors, notes)
            self.assertEqual(errors, [".omp/WATCHDOG.md is not a file"])
            self.assertIn("BUGBOT.md omitted (allowed)", notes)

    def test_combined_form_can_be_copied_without_optional_siblings(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            change = docs / "changes/example"
            change.mkdir(parents=True)
            (docs / "template").mkdir()
            for name in ("00-PROJECT.md", "template/DESIGN_DOCS_GUIDE.md", "02-TODO.md"):
                (docs / name).write_text("# Placeholder\n", encoding="utf-8")
            (change / "01-CHANGE.md").write_text(
                combined_form_source().read_text(encoding="utf-8"),
                encoding="utf-8",
            )

            errors = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_relative_links(errors, [])
            self.assertEqual(errors, [])

    def test_main_accepts_an_arbitrary_materialized_root(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "build" / "artifact"
            write_minimal_artifact(root)

            previous_root = CHECK_DOCS.ROOT
            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.main(["--root", str(root)])

            self.assertEqual(result, 0, stderr.getvalue())
            self.assertIn("All checks passed", stdout.getvalue())
            self.assertEqual(CHECK_DOCS.ROOT, previous_root)

    def test_whole_skill_bundle_may_be_omitted_with_its_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(
                root,
                "AGENTS.md",
                "# Project\n\n"
                "[analysis](./.agents/skills/project-analysis/SKILL.md)\n",
            )
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Documentation Guide\n\n- **Template version:** 1.0.0\n\n"
                "[policy](../../.agents/skills/review-round/agents/openai.yaml)\n",
            )

            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(root)
            self.assertEqual(result, 0, stderr.getvalue())
            self.assertIn("Bundled skills omitted (allowed): 6 skills", stdout.getvalue())
            self.assertIn(
                "Links into omitted bundled skills: 2 (allowed)", stdout.getvalue()
            )

            write(root, "docs/OTHER.md", "[missing](./missing.md)\n")
            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(root)
            self.assertEqual(result, 1)
            self.assertIn("docs/OTHER.md: ./missing.md", stderr.getvalue())

    def test_partial_skill_omission_is_still_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(
                root,
                "AGENTS.md",
                "# Project\n\n[design](./.agents/skills/design-docs/SKILL.md)\n",
            )
            (root / ".agents/skills/design-docs/SKILL.md").unlink()

            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(root)
            self.assertEqual(result, 1)
            self.assertIn(
                "Skill files are missing: .agents/skills/design-docs/SKILL.md",
                stderr.getvalue(),
            )
            self.assertIn(
                "AGENTS.md: ./.agents/skills/design-docs/SKILL.md", stderr.getvalue()
            )
            self.assertNotIn("Bundled skills omitted", stdout.getvalue())

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "AGENTS.md", "# Project\n")
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Documentation Guide\n\n- **Template version:** 1.0.0\n",
            )
            write(root, ".claude/skills/bugfix/SKILL.md", skill_entry("bugfix"))

            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(root)
            self.assertEqual(result, 1)
            self.assertIn(
                "Skill source is missing: .agents/skills/bugfix/SKILL.md",
                stderr.getvalue(),
            )

    def test_internal_source_exclusions_are_top_level_only(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, "locales/en/BROKEN.md", "[missing](./missing.txt)\n")
            write(root, "template/common/BROKEN.md", "[missing](./missing.txt)\n")
            write(root, "docs/locales/BROKEN.md", "[missing](./missing.txt)\n")

            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(
                    root, excluded_top_level=("locales", "template")
                )
            self.assertEqual(result, 1)
            self.assertIn("docs/locales/BROKEN.md", stderr.getvalue())
            self.assertNotIn("locales/en/BROKEN.md", stderr.getvalue())
            self.assertNotIn("template/common/BROKEN.md", stderr.getvalue())

            (root / "docs/locales/BROKEN.md").unlink()
            stdout = io.StringIO()
            stderr = io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = CHECK_DOCS.run_checks(
                    root, excluded_top_level=("locales", "template")
                )
            self.assertEqual(result, 0, stderr.getvalue())

            stderr = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(
                stderr
            ):
                result = CHECK_DOCS.main(["--root", str(root)])
            self.assertEqual(result, 1)
            self.assertIn("locales/en/BROKEN.md", stderr.getvalue())

    def run_artifact(self, root: Path, *arguments: str) -> tuple[object, str, str]:
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                result = CHECK_DOCS.main(["--root", str(root), *arguments])
            except SystemExit as error:
                result = error.code
            except OSError as error:
                self.fail("the checker stopped at a path it cannot read: %s" % error)
        return result, stdout.getvalue(), stderr.getvalue()

    def test_directory_symlinks_outside_contract_folders_are_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, "env/lib/notes.md", "# Note\n")
            write(root, "assets/shared/readme.md", "# Shared\n")
            (root / "public").mkdir()
            self.symlink_or_skip(root / "env/lib64", "lib", target_is_directory=True)
            self.symlink_or_skip(
                root / "public/shared", Path("..", "assets", "shared"), target_is_directory=True
            )
            result, stdout, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)
            self.assertIn("env/lib64 (directory symlink)", stdout)
            self.assertIn("public/shared (directory symlink)", stdout)

    def test_directory_symlinks_in_contract_folders_stay_errors(self) -> None:
        for link in ("docs/shared", ".claude/shared", ".agents/shared"):
            with self.subTest(link=link), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                write_minimal_artifact(root)
                write(root, "assets/readme.md", "# Shared\n")
                (root / link).parent.mkdir(exist_ok=True)
                self.symlink_or_skip(root / link, Path("..", "assets"), target_is_directory=True)
                result, _, stderr = self.run_artifact(root)
                self.assertEqual(result, 1)
                self.assertIn("Markdown directory symlinks are not supported: " + link, stderr)

    def test_nested_checkouts_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, ".claude/worktrees/feature/.git", "gitdir: /elsewhere\n")
            write(root, "libs/module/.git/HEAD", "ref: refs/heads/main\n")
            for folder in (".claude/worktrees/feature", "libs/module"):
                write(root, folder + "/README.md", "[broken](./NOPE.md)\n")
            result, stdout, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)
            self.assertIn(".claude/worktrees/feature (nested checkout)", stdout)
            self.assertIn("libs/module (nested checkout)", stdout)

    def test_contract_folders_are_scanned_despite_a_git_entry(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, "docs/.git", "gitdir: /elsewhere\n")
            write(root, "docs/BROKEN.md", "[broken](./NOPE.md)\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn("docs/BROKEN.md: ./NOPE.md", stderr)

    def test_exclude_option_skips_the_named_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            for name in ("ios/Pods/Lib/README.md", "deps/README.md", "NOTES.md"):
                write(root, name, "[broken](./NOPE.md)\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn("ios/Pods/Lib/README.md", stderr)
            result, stdout, stderr = self.run_artifact(
                root, "--exclude", "ios/Pods", "--exclude", "deps/", "--exclude", "NOTES.md"
            )
            self.assertEqual(result, 0, stderr)
            self.assertIn("ios/Pods (excluded)", stdout)
            for value in ("", ".", "..", "docs/../..", str(root)):
                with self.subTest(value=value):
                    result, stdout, stderr = self.run_artifact(root, "--exclude", value)
                    self.assertEqual(result, 2)
                    self.assertIn("--exclude needs a path inside the root", stderr)
                    self.assertNotIn("All checks passed", stdout)

    def test_a_project_skill_sharing_a_bundled_name_is_not_a_bundle_copy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write(root, "AGENTS.md", "# Project\n\n[design](./.agents/skills/design-docs/SKILL.md)\n")
            write(root, "CLAUDE.md", "@AGENTS.md\n")
            write(
                root,
                "docs/template/DOCS_GUIDE.md",
                "# Documentation Guide\n\n- **Template version:** 1.0.0\n",
            )
            write(root, ".claude/skills/pr-review/SKILL.md", "# Our own review\n")
            write(root, ".agents/skills/refactor/SKILL.md", "# Our own refactor\n")
            result, stdout, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)
            self.assertIn("Bundled skills omitted (allowed)", stdout)
            write(
                root,
                ".claude/skills/pr-review/SKILL.md",
                "# Our own review\n\n[steps](./references/steps.md)\n",
            )
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn(".claude/skills/pr-review/SKILL.md: ./references/steps.md", stderr)

            # A name the bundle also uses is still the project's own file, except
            # where a template document means the bundle.
            write(root, ".agents/skills/review-round/SKILL.md", "# Our own round\n")
            write(
                root,
                "docs/template/GUIDE.md",
                "[policy](../../.agents/skills/review-round/agents/openai.yaml)\n",
            )
            write(
                root,
                ".claude/skills/pr-review/SKILL.md",
                "# Our own review\n\n[flow](./references/workflow.md)\n",
            )
            write(root, "docs/ours.md", "[m](../.claude/skills/pr-review/references/review-method.md)\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn(".claude/skills/pr-review/SKILL.md: ./references/workflow.md", stderr)
            self.assertIn(
                "docs/ours.md: ../.claude/skills/pr-review/references/review-method.md", stderr
            )
            self.assertNotIn("openai.yaml", stderr)

            # A link written in that skill stays its own, even into the other
            # tool folder, which holds no skill of the name.
            write(
                root,
                ".claude/skills/pr-review/SKILL.md",
                "# Our own review\n\n[other](../../../.agents/skills/pr-review/SKILL.md)\n",
            )
            write(
                root,
                ".claude/skills/pr-review/references/note.md",
                "[far](../../bugfix/SKILL.md)\n",
            )
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn(
                ".claude/skills/pr-review/SKILL.md: ../../../.agents/skills/pr-review/SKILL.md",
                stderr,
            )
            self.assertIn(
                ".claude/skills/pr-review/references/note.md: ../../bugfix/SKILL.md", stderr
            )

    def test_project_owned_skills_are_skipped_when_other_bundles_exist(self) -> None:
        for location in (".agents", ".claude"):
            with self.subTest(location=location), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                write_minimal_artifact(root)
                for relative in (
                    ".agents/skills/refactor/SKILL.md",
                    ".agents/skills/refactor/references/analysis.md",
                    ".agents/skills/refactor/references/proposal.md",
                    ".agents/skills/refactor/references/workflow.md",
                    ".agents/skills/refactor/agents/openai.yaml",
                ):
                    (root / relative).unlink()
                write(
                    root,
                    location + "/skills/refactor/SKILL.md",
                    "# Our own refactor\n",
                )
                result, _, stderr = self.run_artifact(root)
                self.assertEqual(result, 0, stderr)
                self.assertNotIn("Codex explicit-invocation config is missing", stderr)
                self.assertNotIn("Skill files are missing", stderr)

    def test_codex_policy_skip_is_reported_when_bundle_is_omitted(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(
                root,
                ".agents/skills/bugfix/agents/openai.yaml",
                "policy:\n  allow_implicit_invocation: true\n",
            )
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn("Codex implicit invocation is enabled", stderr)
            for entry in (root / ".agents/skills").glob("*/SKILL.md"):
                text = entry.read_text(encoding="utf-8")
                marker = "<!-- template-skill-contract:%s:v1 -->" % entry.parent.name
                entry.write_text(text.replace(marker, ""), encoding="utf-8")
            result, stdout, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)
            self.assertIn(
                "Codex explicit-invocation policy checks skipped (bundled skills omitted)",
                stdout,
            )

    def test_a_bundle_copy_that_lost_its_marker_is_still_compared(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, ".claude/skills/bugfix/SKILL.md", "# Skill\n")
            errors: list[str] = []
            with patch.object(CHECK_DOCS, "ROOT", root):
                CHECK_DOCS.check_skill_copies(errors, [])
            self.assertIn(
                "Skill copies differ: .agents/skills/bugfix/SKILL.md ↔ "
                ".claude/skills/bugfix/SKILL.md",
                errors,
            )

    def test_utf8_byte_order_mark_is_not_part_of_the_text(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            bom = b"\xef\xbb\xbf"
            (root / "CLAUDE.md").write_bytes(bom + b"@AGENTS.md\n")
            (root / "docs/bom.md").write_bytes(bom + b"[ref]: ./template/DOCS_GUIDE.md\n\n[x][ref]\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)
            (root / "docs/bom.md").write_bytes(bom + b"# \xff\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn("docs/bom.md is not UTF-8 text (first invalid byte at offset 5)", stderr)

    def test_numbered_list_invariants_are_compared_across_locales(self) -> None:
        source = (
            "# Review\n## Invariants\n<!-- template-section:project-invariants -->\n\n"
            "1. **Rule:** first\n2) **Other:** second\n"
        )
        bullets = CHECK_DOCS.section_bullets(source, CHECK_DOCS.PROJECT_INVARIANTS_MARKER)
        self.assertEqual(bullets, ["1. **Rule:** first", "2) **Other:** second"])

    def test_footnotes_are_not_reference_definitions(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(root, "docs/note.md", "Text[^1] and [^why].\n\n[^1]: See\n[^why]: history\n")
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 0, stderr)

    def test_reference_definition_after_footnote_is_checked(self) -> None:
        for document, target in (
            ("Text[^1].\n\n[^1]: See\n[ref]: ./missing-ref.md\n", "missing-ref.md"),
            (
                "Prose line\n[^1]: See\n[ref]: ./paragraph-ref.md\n",
                "paragraph-ref.md",
            ),
        ):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                write_minimal_artifact(root)
                write(root, "docs/note.md", document)
                result, _, stderr = self.run_artifact(root)
                self.assertEqual(result, 1)
                self.assertIn("docs/note.md: ./" + target, stderr)

    def test_a_backtick_in_a_table_cell_does_not_hide_other_cells(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            write(
                root,
                "docs/table.md",
                "| Name ` | [h](./header-missing.md) |\n"
                "| --- | --- |\n"
                "| a ` | [a](./a-missing.md) |\n"
                "| b ` | [b](./b-missing.md) |\n"
                "| `[in](./in-code.md)` | [c](./c-missing.md) |\n"
                "| `x \\| [in](./in-code.md)` | ok |\n"
                "| `x \\\\| [even](./even-missing.md) ` |\n"
                "| `x \\\\\\| [in](./in-code.md)` | ok |\n"
                "\n"
                "> | x ` | y |\n"
                "> | :-- | --: |\n"
                "> | [q](./quoted-missing.md) | ` |\n"
                "\n"
                "Prose ` before a table\n"
                "[d](./d-missing.md) ` | pipes without outer ones\n"
                "--- | ---\n"
                "e ` | [e](./e-missing.md)\n"
                "\n"
                "- | Name ` | [f](./f-missing.md) |\n"
                "  | --- | --- |\n"
                "  | g ` | [g](./g-missing.md) |\n"
                "\n"
                "1. - | k ` | [k](./k-missing.md) |\n"
                "     | --- | --- |\n"
                "     | x ` | y |\n"
                "\n"
                # Not indented to the item, so it continues the item's paragraph.
                "- | m ` | n |\n"
                "| --- | --- |\n"
                "[in](./in-code.md) ` | o |\n",
            )
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            reported = sorted(
                line.rsplit("/", 1)[-1] for line in stderr.splitlines() if "-missing.md" in line
            )
            self.assertEqual(
                reported,
                sorted(
                    name + "-missing.md"
                    for name in ("header", "a", "b", "c", "quoted", "d", "e", "even", "f", "g", "k")
                ),
            )
            self.assertNotIn("in-code", stderr)

    def test_an_overlong_link_target_is_reported_not_raised(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_minimal_artifact(root)
            name = "n" * 300 + ".md"
            write(root, "docs/long.md", "[x](./%s)\n\nSee [y](./%s) §1.\n" % (name, name))
            result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            self.assertIn("docs/long.md: ./%s" % name, stderr)
            self.assertIn("(document target does not exist)", stderr)
            self.assertNotIn("cannot be read", stderr)

    def test_an_unreadable_file_is_named_and_other_checks_still_run(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            write_minimal_artifact(root)
            write(root, "docs/locked.md", "# Locked\n")
            write(root, "docs/other.md", "[x](./MISSING.md)\n")
            write(root, ".claude/skills/bugfix/SKILL.md", skill_entry("bugfix"))
            locked = {root / "docs/locked.md", root / ".claude/skills/bugfix/SKILL.md"}
            read_text, read_bytes = Path.read_text, Path.read_bytes

            def refuse(read):
                def reader(path, *args, **kwargs):
                    if path in locked:
                        raise PermissionError(13, "Permission denied", str(path))
                    return read(path, *args, **kwargs)

                return reader

            with patch.object(Path, "read_text", refuse(read_text)), patch.object(
                Path, "read_bytes", refuse(read_bytes)
            ):
                result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            errors = stderr.splitlines()
            self.assertIn("docs/locked.md cannot be read: Permission denied", errors)
            self.assertIn(".claude/skills/bugfix/SKILL.md cannot be read: Permission denied", errors)
            self.assertFalse(any("Skill copies differ: .agents/skills/bugfix" in line for line in errors), errors)
            self.assertTrue(any("docs/other.md: ./MISSING.md" in line for line in errors), errors)

    def test_an_unreadable_directory_is_named_and_other_checks_still_run(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            write_minimal_artifact(root)
            write(root, "docs/locked/BROKEN.md", "[x](./MISSING-LOCKED.md)\n")
            write(root, "docs/other.md", "[x](./MISSING.md)\n")
            locked = root / "docs/locked"
            scandir = os.scandir

            def refuse(path):
                if os.path.normcase(str(path)) == os.path.normcase(str(locked)):
                    raise PermissionError(13, "Permission denied", str(locked))
                return scandir(path)

            with patch.object(CHECK_DOCS.os, "scandir", side_effect=refuse):
                result, _, stderr = self.run_artifact(root)
            self.assertEqual(result, 1)
            errors = stderr.splitlines()
            self.assertIn("docs/locked cannot be read: Permission denied", errors)
            self.assertTrue(any("docs/other.md: ./MISSING.md" in line for line in errors), errors)


if __name__ == "__main__":
    unittest.main()
