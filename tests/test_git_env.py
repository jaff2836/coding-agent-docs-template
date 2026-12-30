from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


TESTS_ROOT = Path(__file__).resolve().parent

# Every test that runs git in a temporary repository of its own.
GIT_TESTS = (
    "test_check_docs.MaintainerCheckDocsTests"
    ".test_source_git_attributes_keep_maintainer_and_payload_paths_lf",
    "test_export_template.ExportTemplateTests"
    ".test_exported_gitattributes_keep_only_template_files_lf",
    "test_package_release.PackageReleaseTests"
    ".test_source_revision_binding_requires_exact_clean_git_root",
    "test_package_release.PackageReleaseTests"
    ".test_source_revision_rejects_paths_hidden_from_git_status",
    "test_verify_release.VerifyReleaseTests"
    ".test_local_gates_check_whitespace_in_the_whole_commit",
)


class GitEnvironmentTests(unittest.TestCase):
    def test_git_tests_ignore_the_callers_git_repository_and_configuration(self) -> None:
        inherited = {
            name: value
            for name, value in os.environ.items()
            if not name.startswith("GIT_")
        }
        environment = dict(
            inherited, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1"
        )
        with tempfile.TemporaryDirectory(prefix="git-env-caller-") as directory:
            caller = Path(directory)

            def git(*arguments: str) -> str:
                return subprocess.run(
                    ["git", "-c", "user.name=caller",
                     "-c", "user.email=caller@example.test", *arguments],
                    cwd=caller, env=environment, check=True,
                    capture_output=True, text=True,
                ).stdout

            git("init", "--quiet")
            git("commit", "--quiet", "--allow-empty", "-m", "caller")
            head = git("rev-parse", "HEAD")
            index = caller / "hook-index"
            # A user configuration under which every commit fails.
            home = caller / "home"
            home.mkdir()
            (home / ".gitconfig").write_text(
                "[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = no-such-gpg\n",
                encoding="utf-8",
            )
            # git reads these from XDG_CONFIG_HOME without any configuration.
            (home / "git").mkdir()
            (home / "git" / "attributes").write_text(
                "* text eol=crlf\n*.md whitespace=-blank-at-eol\n", encoding="utf-8"
            )
            (home / "git" / "ignore").write_text("*.md\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "unittest", *GIT_TESTS],
                cwd=TESTS_ROOT,
                env=dict(
                    inherited,
                    HOME=str(home),
                    XDG_CONFIG_HOME=str(home),
                    GIT_DIR=str(caller / ".git"),
                    GIT_INDEX_FILE=str(index),
                ),
                capture_output=True, text=True, errors="replace",
            )

            self.assertEqual(git("rev-parse", "HEAD"), head)
            self.assertFalse(index.exists())
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
