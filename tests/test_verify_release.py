from __future__ import annotations

import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(REPOSITORY_ROOT / "scripts"))
import package_release as PACKAGE_RELEASE  # noqa: E402
import verify_release as VERIFY_RELEASE  # noqa: E402
sys.path.insert(0, str(REPOSITORY_ROOT / "tests"))
from git_env import isolate_git_environment  # noqa: E402


VERSION = "2.1.0"
SOURCE_COMMIT = "a" * 40
MAIN_COMMIT = "b" * 40
REPOSITORY = "jaff2836/coding-agent-docs-template"


class VerifyReleaseTests(unittest.TestCase):
    def setUp(self) -> None:
        isolate_git_environment(self)
        self.temporary = tempfile.TemporaryDirectory(prefix="verify-release-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)

    def test_compare_assets_requires_exact_inventory_and_bytes(self) -> None:
        expected = {"one": b"1", "two": b"2"}
        VERIFY_RELEASE._compare_assets(expected, dict(expected), "fixture")
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "inventory"):
            VERIFY_RELEASE._compare_assets(expected, {"one": b"1"}, "fixture")
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "bytes differ: two"):
            VERIFY_RELEASE._compare_assets(
                expected, {"one": b"1", "two": b"changed"}, "fixture"
            )

    def test_tree_file_modes_follow_platform_semantics(self) -> None:
        for mode in (0o644, 0o666):
            VERIFY_RELEASE._verify_tree_file_mode(mode, "AGENTS.md", "nt")
        with self.assertRaisesRegex(
            VERIFY_RELEASE.VerificationError, "read-only on Windows"
        ):
            VERIFY_RELEASE._verify_tree_file_mode(0o444, "AGENTS.md", "nt")

        VERIFY_RELEASE._verify_tree_file_mode(0o644, "AGENTS.md", "posix")
        with self.assertRaisesRegex(
            VERIFY_RELEASE.VerificationError, "mode is not 0644"
        ):
            VERIFY_RELEASE._verify_tree_file_mode(0o666, "AGENTS.md", "posix")

    def test_repeated_package_must_be_byte_identical(self) -> None:
        first = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"asset": b"one"}, manifest={"version": VERSION}
        )
        second = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"asset": b"two"}, manifest={"version": VERSION}
        )
        with patch.object(
            VERIFY_RELEASE.package_release,
            "build_release_artifacts",
            side_effect=(first, second),
        ):
            with self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError, "repeated package asset bytes differ"
            ):
                VERIFY_RELEASE._build_reproducible_assets(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    repository=REPOSITORY,
                )

    def test_remote_refs_bind_annotated_tag_and_synchronized_main(self) -> None:
        tag_ref = "refs/tags/v%s" % VERSION

        def command(arguments, *, cwd):
            self.assertEqual(cwd, self.root)
            if arguments[:3] == ["git", "cat-file", "-t"]:
                return b"tag\n"
            if arguments[:3] == ["git", "cat-file", "-e"]:
                return b""
            if arguments[:2] == ["git", "rev-parse"]:
                return (SOURCE_COMMIT + "\n").encode("ascii")
            if arguments[:3] == ["git", "merge-base", "--is-ancestor"]:
                return b""
            self.fail("unexpected command: %r" % (arguments,))

        with patch.object(
            VERIFY_RELEASE,
            "_ls_remote",
            side_effect=(
                {"refs/heads/main": MAIN_COMMIT},
                {
                    "refs/heads/main": MAIN_COMMIT,
                    tag_ref: "c" * 40,
                    tag_ref + "^{}": SOURCE_COMMIT,
                },
            ),
        ), patch.object(VERIFY_RELEASE, "_command", side_effect=command):
            self.assertEqual(
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                ),
                MAIN_COMMIT,
            )

    def test_remote_refs_distinguish_missing_object_shallow_and_non_ancestor(self) -> None:
        tag_ref = "refs/tags/v%s" % VERSION
        remote_refs = (
            {"refs/heads/main": MAIN_COMMIT},
            {
                "refs/heads/main": MAIN_COMMIT,
                tag_ref: "c" * 40,
                tag_ref + "^{}": SOURCE_COMMIT,
            },
        )

        def command(arguments, *, cwd):
            self.assertEqual(cwd, self.root)
            if arguments[:3] == ["git", "cat-file", "-t"]:
                return b"tag\n"
            if arguments[:2] == ["git", "rev-parse"]:
                return (SOURCE_COMMIT + "\n").encode("ascii")
            if arguments[:3] == ["git", "cat-file", "-e"]:
                raise VERIFY_RELEASE.VerificationError("missing object")
            self.fail("unexpected command: %r" % (arguments,))

        with patch.object(
            VERIFY_RELEASE, "_ls_remote", side_effect=remote_refs
        ), patch.object(VERIFY_RELEASE, "_command", side_effect=command):
            with self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError,
                "not available locally; fetch it",
            ):
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                )

        def non_ancestor_command(arguments, *, cwd):
            self.assertEqual(cwd, self.root)
            if arguments[:3] == ["git", "cat-file", "-t"]:
                return b"tag\n"
            if arguments == ["git", "rev-parse", "--is-shallow-repository"]:
                return b"false\n"
            if arguments[:2] == ["git", "rev-parse"]:
                return (SOURCE_COMMIT + "\n").encode("ascii")
            if arguments[:3] == ["git", "cat-file", "-e"]:
                return b""
            if arguments[:3] == ["git", "merge-base", "--is-ancestor"]:
                raise VERIFY_RELEASE.VerificationError("not an ancestor")
            self.fail("unexpected command: %r" % (arguments,))

        with patch.object(
            VERIFY_RELEASE, "_ls_remote", side_effect=remote_refs
        ), patch.object(
            VERIFY_RELEASE, "_command", side_effect=non_ancestor_command
        ):
            with self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError,
                "release source commit is not an ancestor",
            ):
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                )

        def shallow_command(arguments, *, cwd):
            self.assertEqual(cwd, self.root)
            if arguments[:3] == ["git", "cat-file", "-t"]:
                return b"tag\n"
            if arguments == ["git", "rev-parse", "--is-shallow-repository"]:
                return b"true\n"
            if arguments[:2] == ["git", "rev-parse"]:
                return (SOURCE_COMMIT + "\n").encode("ascii")
            if arguments[:3] == ["git", "cat-file", "-e"]:
                return b""
            if arguments[:3] == ["git", "merge-base", "--is-ancestor"]:
                raise VERIFY_RELEASE.VerificationError("history is incomplete")
            self.fail("unexpected command: %r" % (arguments,))

        with patch.object(
            VERIFY_RELEASE, "_ls_remote", side_effect=remote_refs
        ), patch.object(VERIFY_RELEASE, "_command", side_effect=shallow_command):
            with self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError,
                "local repository is shallow; fetch complete history",
            ):
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                )

    def test_remote_refs_reject_main_drift_and_lightweight_tag(self) -> None:
        with patch.object(
            VERIFY_RELEASE,
            "_ls_remote",
            side_effect=(
                {"refs/heads/main": "a" * 40},
                {"refs/heads/main": "b" * 40},
            ),
        ):
            with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "main differ"):
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                )

        with patch.object(
            VERIFY_RELEASE,
            "_ls_remote",
            side_effect=(
                {"refs/heads/main": MAIN_COMMIT},
                {
                    "refs/heads/main": MAIN_COMMIT,
                    "refs/tags/v%s" % VERSION: SOURCE_COMMIT,
                },
            ),
        ):
            with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "annotated tag"):
                VERIFY_RELEASE._verify_remote_refs(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    origin_remote="origin",
                    github_remote="github",
                )

    def test_candidate_draft_must_not_be_a_prerelease(self) -> None:
        # A prerelease draft publishes as an immutable prerelease that never becomes Latest.
        tag = "v%s" % VERSION
        for prerelease in (True, None):
            with self.subTest(prerelease=prerelease), self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError, "prerelease"
            ):
                VERIFY_RELEASE._require_release_shape(
                    {"tag_name": tag, "draft": True, "immutable": False, "prerelease": prerelease},
                    tag=tag,
                    draft=True,
                    immutable=False,
                )

    def test_local_gates_check_whitespace_in_the_whole_commit(self) -> None:
        # The checkout must be clean, so the gate has to inspect committed content.
        run_git = VERIFY_RELEASE._command

        def git_only(arguments, *, cwd, input=None):
            if str(arguments[0]) != "git":
                return b""
            extra = {} if input is None else {"input": input}
            return run_git(arguments, cwd=cwd, **extra)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            git = ["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid"]
            subprocess.run(git + ["init", "-q"], cwd=root, check=True)
            (root / "doc.md").write_bytes(b"trailing space \n")
            subprocess.run(git + ["add", "doc.md"], cwd=root, check=True)
            subprocess.run(git + ["commit", "-q", "-m", "fixture"], cwd=root, check=True)
            head = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True
            ).stdout.strip()
            with patch.object(VERIFY_RELEASE, "_command", side_effect=git_only), \
                    self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "doc.md"):
                VERIFY_RELEASE._run_local_gates(root, head)

    def test_release_shape_separates_draft_and_immutable_publication(self) -> None:
        tag = "v%s" % VERSION
        VERIFY_RELEASE._require_release_shape(
            {"tag_name": tag, "draft": True, "immutable": False, "prerelease": False},
            tag=tag,
            draft=True,
            immutable=False,
        )
        VERIFY_RELEASE._require_release_shape(
            {
                "tag_name": tag,
                "draft": False,
                "immutable": True,
                "prerelease": False,
            },
            tag=tag,
            draft=False,
            immutable=True,
        )
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "draft state"):
            VERIFY_RELEASE._require_release_shape(
                {"tag_name": tag, "draft": False, "immutable": False},
                tag=tag,
                draft=True,
                immutable=False,
            )
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "immutable state"):
            VERIFY_RELEASE._require_release_shape(
                {
                    "tag_name": tag,
                    "draft": False,
                    "immutable": False,
                    "prerelease": False,
                },
                tag=tag,
                draft=False,
                immutable=True,
            )

    def test_draft_metadata_uses_draft_aware_release_view(self) -> None:
        tag = "v%s" % VERSION
        output = (
            b'{"databaseId":42,"tagName":"v2.1.0","isDraft":true,'
            b'"isImmutable":false,"isPrerelease":false}'
        )
        with patch.object(VERIFY_RELEASE, "_command", return_value=output) as command:
            metadata = VERIFY_RELEASE._draft_release_metadata(
                self.root, REPOSITORY, tag
            )
        command.assert_called_once_with(
            [
                "gh",
                "release",
                "view",
                tag,
                "--repo",
                REPOSITORY,
                "--json",
                "databaseId,tagName,isDraft,isImmutable,isPrerelease",
            ],
            cwd=self.root,
        )
        self.assertEqual(
            metadata,
            {
                "id": 42,
                "tag_name": tag,
                "draft": True,
                "immutable": False,
                "prerelease": False,
            },
        )

    def test_download_release_assets_reads_only_regular_files(self) -> None:
        expected = {"asset-one": b"one", "asset-two": b"two"}

        def command(arguments, *, cwd):
            self.assertEqual(cwd, self.root)
            destination = Path(arguments[arguments.index("--dir") + 1])
            for name, data in expected.items():
                (destination / name).write_bytes(data)
            return b""

        with patch.object(VERIFY_RELEASE, "_command", side_effect=command):
            self.assertEqual(
                VERIFY_RELEASE._download_release_assets(
                    self.root, REPOSITORY, "v%s" % VERSION
                ),
                expected,
            )

    def test_candidate_orchestrates_gates_refs_draft_comparison_and_e2e(self) -> None:
        artifacts = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"asset": b"bytes"}, manifest={"version": VERSION}
        )
        served: list[bytes] = []

        def served_during_e2e(repository_root, *, release_url, version, artifacts, base_version):
            # The installer must reach the draft bytes in its non-GitHub URL layout.
            for selector in ("latest", version):
                served.append(
                    VERIFY_RELEASE.installer._fetch(
                        VERIFY_RELEASE.installer._asset_url(release_url, selector, "asset"),
                        1024,
                    )
                )
        metadata = {
            "tag_name": "v%s" % VERSION,
            "draft": True,
            "immutable": False,
            "prerelease": False,
        }
        with patch.object(VERIFY_RELEASE, "_run_local_gates") as gates, patch.object(
            VERIFY_RELEASE, "_build_reproducible_assets", return_value=artifacts
        ) as build, patch.object(
            VERIFY_RELEASE, "_verify_remote_refs", return_value=MAIN_COMMIT
        ) as refs, patch.object(
            VERIFY_RELEASE, "_draft_release_metadata", return_value=metadata
        ) as release, patch.object(
            VERIFY_RELEASE, "_download_release_assets", return_value=dict(artifacts.files)
        ) as download, patch.object(
            VERIFY_RELEASE, "_verify_published_e2e", side_effect=served_during_e2e
        ) as e2e:
            with redirect_stdout(io.StringIO()):
                VERIFY_RELEASE.verify_candidate(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    repository=REPOSITORY,
                    origin_remote="origin",
                    github_remote="github",
                )
        gates.assert_called_once_with(self.root.resolve(), SOURCE_COMMIT)
        build.assert_called_once()
        refs.assert_called_once()
        release.assert_called_once_with(self.root.resolve(), REPOSITORY, "v%s" % VERSION)
        download.assert_called_once_with(self.root.resolve(), REPOSITORY, "v%s" % VERSION)
        e2e.assert_called_once()
        self.assertEqual(e2e.call_args.args, (self.root.resolve(),))
        self.assertEqual(e2e.call_args.kwargs["version"], VERSION)
        self.assertIs(e2e.call_args.kwargs["artifacts"], artifacts)
        self.assertTrue(e2e.call_args.kwargs["release_url"].startswith("http://127.0.0.1:"))
        self.assertIsNone(e2e.call_args.kwargs["base_version"])
        self.assertEqual(served, [b"bytes", b"bytes"])

    def test_candidate_serves_the_published_base_release_for_base_aware_e2e(self) -> None:
        artifacts = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"asset": b"current"}, manifest={"version": VERSION}
        )
        metadata = {
            "tag_name": "v%s" % VERSION, "draft": True, "immutable": False, "prerelease": False
        }
        downloads = {"v%s" % VERSION: {"asset": b"current"}, "v2.0.0": {"asset": b"base"}}
        served: list[bytes] = []

        def served_during_e2e(repository_root, *, release_url, version, artifacts, base_version):
            for selector in ("latest", version, base_version):
                served.append(
                    VERIFY_RELEASE.installer._fetch(
                        VERIFY_RELEASE.installer._asset_url(release_url, selector, "asset"),
                        1024,
                    )
                )

        with patch.object(VERIFY_RELEASE, "_run_local_gates"), patch.object(
            VERIFY_RELEASE, "_build_reproducible_assets", return_value=artifacts
        ), patch.object(
            VERIFY_RELEASE, "_verify_remote_refs", return_value=MAIN_COMMIT
        ), patch.object(
            VERIFY_RELEASE, "_draft_release_metadata", return_value=metadata
        ), patch.object(
            VERIFY_RELEASE,
            "_release_metadata",
            return_value={
                "tag_name": "v2.0.0",
                "draft": False,
                "immutable": True,
                "prerelease": False,
            },
        ) as base_release, patch.object(
            VERIFY_RELEASE,
            "_download_release_assets",
            side_effect=lambda _root, _repository, tag: dict(downloads[tag]),
        ) as download, patch.object(
            VERIFY_RELEASE, "_verify_published_e2e", side_effect=served_during_e2e
        ) as e2e:
            with redirect_stdout(io.StringIO()):
                VERIFY_RELEASE.verify_candidate(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    repository=REPOSITORY,
                    origin_remote="origin",
                    github_remote="github",
                    base_version="2.0.0",
                )
        self.assertEqual(
            [call.args[2] for call in download.call_args_list],
            ["v%s" % VERSION, "v2.0.0"],
        )
        base_release.assert_called_once_with(self.root.resolve(), REPOSITORY, "v2.0.0")
        self.assertEqual(e2e.call_args.kwargs["base_version"], "2.0.0")
        self.assertEqual(served, [b"current", b"current", b"base"])

        for invalid in ("2.1.0", "3.0.0", "latest"):
            with self.subTest(base_version=invalid), patch.object(
                VERIFY_RELEASE, "_run_local_gates"
            ) as gates:
                with self.assertRaises(VERIFY_RELEASE.installer.InstallerError):
                    VERIFY_RELEASE.verify_candidate(
                        self.root,
                        version=VERSION,
                        source_commit=SOURCE_COMMIT,
                        repository=REPOSITORY,
                        origin_remote="origin",
                        github_remote="github",
                        base_version=invalid,
                    )
                gates.assert_not_called()

    def test_candidate_rejects_a_base_release_that_is_not_published(self) -> None:
        artifacts = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"asset": b"current"}, manifest={"version": VERSION}
        )
        draft = {
            "tag_name": "v%s" % VERSION, "draft": True, "immutable": False, "prerelease": False
        }
        for base_metadata, message in (
            ({"tag_name": "v2.0.0", "draft": True, "immutable": False}, "draft state"),
            (
                {"tag_name": "v2.0.0", "draft": False, "immutable": True, "prerelease": True},
                "prerelease",
            ),
        ):
            with self.subTest(message=message), patch.object(
                VERIFY_RELEASE, "_run_local_gates"
            ) as gates, patch.object(
                VERIFY_RELEASE, "_build_reproducible_assets", return_value=artifacts
            ), patch.object(
                VERIFY_RELEASE, "_verify_remote_refs", return_value=MAIN_COMMIT
            ), patch.object(
                VERIFY_RELEASE, "_draft_release_metadata", return_value=draft
            ), patch.object(
                VERIFY_RELEASE, "_release_metadata", return_value=base_metadata
            ), patch.object(
                VERIFY_RELEASE,
                "_download_release_assets",
                return_value={"asset": b"current"},
            ) as download, patch.object(VERIFY_RELEASE, "_verify_published_e2e"):
                with redirect_stdout(io.StringIO()), self.assertRaisesRegex(
                    VERIFY_RELEASE.VerificationError, message
                ):
                    VERIFY_RELEASE.verify_candidate(
                        self.root,
                        version=VERSION,
                        source_commit=SOURCE_COMMIT,
                        repository=REPOSITORY,
                        origin_remote="origin",
                        github_remote="github",
                        base_version="2.0.0",
                    )
                gates.assert_not_called()
                download.assert_not_called()

    def test_published_requires_latest_identity_and_runs_e2e(self) -> None:
        artifacts = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"installer.py": b"installer", "asset": b"bytes"},
            manifest={"version": VERSION, "locales": {}},
        )
        metadata = {
            "id": 42,
            "tag_name": "v%s" % VERSION,
            "draft": False,
            "immutable": True,
            "prerelease": False,
        }
        release_url = "https://github.com/%s/releases" % REPOSITORY
        with patch.object(
            VERIFY_RELEASE.package_release, "verify_source_revision"
        ) as source, patch.object(
            VERIFY_RELEASE.package_release,
            "build_release_artifacts",
            return_value=artifacts,
        ), patch.object(
            VERIFY_RELEASE, "_verify_remote_refs", return_value=MAIN_COMMIT
        ), patch.object(
            VERIFY_RELEASE, "_release_metadata", return_value=metadata
        ), patch.object(
            VERIFY_RELEASE, "_latest_release_metadata", return_value=dict(metadata)
        ), patch.object(
            VERIFY_RELEASE, "_download_release_assets", return_value=dict(artifacts.files)
        ), patch.object(VERIFY_RELEASE, "_verify_published_e2e") as e2e:
            with redirect_stdout(io.StringIO()):
                VERIFY_RELEASE.verify_published(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    repository=REPOSITORY,
                    release_url=release_url,
                    origin_remote="origin",
                    github_remote="github",
                    base_version="2.0.0",
                )
        self.assertEqual(source.call_count, 2)
        e2e.assert_called_once_with(
            self.root.resolve(),
            release_url=release_url,
            version=VERSION,
            artifacts=artifacts,
            base_version="2.0.0",
        )

        stale = dict(metadata, id=99, tag_name="v2.0.0")
        with patch.object(
            VERIFY_RELEASE.package_release, "verify_source_revision"
        ), patch.object(
            VERIFY_RELEASE.package_release,
            "build_release_artifacts",
            return_value=artifacts,
        ), patch.object(
            VERIFY_RELEASE, "_verify_remote_refs", return_value=MAIN_COMMIT
        ), patch.object(
            VERIFY_RELEASE, "_release_metadata", return_value=metadata
        ), patch.object(
            VERIFY_RELEASE, "_latest_release_metadata", return_value=stale
        ), patch.object(
            VERIFY_RELEASE, "_download_release_assets", return_value=dict(artifacts.files)
        ):
            with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "not the current"):
                VERIFY_RELEASE.verify_published(
                    self.root,
                    version=VERSION,
                    source_commit=SOURCE_COMMIT,
                    repository=REPOSITORY,
                    release_url=release_url,
                    origin_remote="origin",
                    github_remote="github",
                )

    def test_published_e2e_compares_all_materializations_and_preserves_targets(self) -> None:
        members = {"AGENTS.md": b"agents\n", "README.md": b"readme\n"}
        archive = PACKAGE_RELEASE._zip_bytes(tuple(sorted(members.items())))
        artifacts = PACKAGE_RELEASE.ReleaseArtifacts(
            files={"installer.py": b"installer", "locale.zip": archive},
            manifest={
                "version": VERSION,
                "repository": REPOSITORY,
                "source_commit": SOURCE_COMMIT,
                "locales": {"ko": {"asset": "locale.zip"}},
            },
        )

        def write_members(root: Path) -> None:
            root.mkdir(parents=True, exist_ok=True)
            for name, data in members.items():
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                target.chmod(0o644)

        def source_export(_root, _locale, output, **_kwargs):
            write_members(Path(output))
            return tuple(sorted(members))

        invoked_installer_bytes = []
        base_aware_invocations = []
        refused_install_targets = []

        def command(arguments, *, cwd):
            self.assertGreaterEqual(len(arguments), 4)
            installer_path = Path(arguments[2])
            invoked_installer_bytes.append(installer_path.read_bytes())
            command_name = arguments[3]
            if command_name == "list-locales":
                return ("Release %s (source commit fixture)\n" % VERSION).encode()
            if command_name == "install":
                root = Path(arguments[arguments.index("--repo-root") + 1])
                if root.exists() and any(root.iterdir()):
                    refused_install_targets.append(next(root.iterdir()).name)
                    raise VERIFY_RELEASE.VerificationError(
                        "verification command failed: Install failed: install target "
                        "must be a new path or an empty directory"
                    )
                write_members(root)
                return b""
            if command_name == "export":
                write_members(Path(arguments[arguments.index("--output") + 1]))
                return b""
            if command_name == "adopt":
                output = Path(arguments[arguments.index("--output") + 1])
                write_members(output / "artifact")
                if "--base-version" in arguments:
                    base_aware_invocations.append(tuple(arguments))
                    plan = {
                        "format": "coding-agent-docs-template/adoption-plan",
                        "format_version": 2,
                        "stability": "experimental",
                        "base_release": {
                            "repository": REPOSITORY,
                            "version": "2.0.0",
                            "source_commit": "b" * 40,
                            "locale": "ko",
                        },
                        "release": {
                            "repository": REPOSITORY,
                            "version": VERSION,
                            "source_commit": SOURCE_COMMIT,
                            "locale": "ko",
                        },
                        "guide": "artifact/docs/template/TEMPLATE_GUIDE.md §2",
                        "summary": {
                            "missing": 1,
                            "identical": 0,
                            "merge": 1,
                            "decision": 0,
                            "blocked": 0,
                        },
                        "upgrade_summary": {
                            "unchanged": 0,
                            "template-only": 1,
                            "project-only": 1,
                            "converged": 0,
                            "diverged": 0,
                            "blocked": 0,
                        },
                        "paths": [
                            {
                                "path": "AGENTS.md",
                                "policy": "merge",
                                "status": "missing",
                                "upgrade_status": "template-only",
                                "base_sha256": None,
                                "artifact_sha256": VERIFY_RELEASE.hashlib.sha256(
                                    members["AGENTS.md"]
                                ).hexdigest(),
                                "target_sha256": None,
                                "target": "absent",
                                "reason": "add it",
                            },
                            {
                                "path": "README.md",
                                "policy": "merge",
                                "status": "merge",
                                "upgrade_status": "project-only",
                                "base_sha256": VERIFY_RELEASE.hashlib.sha256(
                                    members["README.md"]
                                ).hexdigest(),
                                "artifact_sha256": VERIFY_RELEASE.hashlib.sha256(
                                    members["README.md"]
                                ).hexdigest(),
                                "target_sha256": VERIFY_RELEASE.hashlib.sha256(
                                    b"# Existing project\n"
                                ).hexdigest(),
                                "target": "file",
                                "reason": "merge it",
                            },
                        ],
                    }
                    (output / "adoption-plan.json").write_text(
                        json.dumps(plan), encoding="utf-8"
                    )
                else:
                    (output / "adoption-plan.json").write_text(
                        '{"summary":{"missing":1,"identical":0,"merge":1,'
                        '"decision":0,"blocked":0}}',
                        encoding="utf-8",
                    )
                return b""
            self.fail("unexpected command: %r" % (arguments,))

        with patch.object(
            VERIFY_RELEASE.export_template, "export_locale", side_effect=source_export
        ), patch.object(
            VERIFY_RELEASE, "_command", side_effect=command
        ), patch.object(VERIFY_RELEASE, "_check_artifact") as artifact_check, patch.object(
            VERIFY_RELEASE.installer,
            "_verified_base_release",
            return_value=(
                {"source_commit": "b" * 40},
                {},
                {"README.md": members["README.md"]},
            ),
        ) as base_release:
            VERIFY_RELEASE._verify_published_e2e(
                self.root,
                release_url="https://example.test/releases/",
                version=VERSION,
                artifacts=artifacts,
                base_version="2.0.0",
            )
        self.assertTrue(invoked_installer_bytes)
        self.assertEqual(set(invoked_installer_bytes), {b"installer"})
        self.assertEqual(artifact_check.call_count, 1)
        self.assertEqual(len(base_aware_invocations), 2)
        base_release.assert_called_with(
            "https://example.test/releases", "2.0.0", "ko", artifacts.manifest
        )
        self.assertEqual(len(refused_install_targets), 4)
        self.assertEqual(
            set(refused_install_targets),
            {"AGENTS.md", ".release-verification-marker"},
        )

    def test_adoption_plan_summary_rejects_malformed_structure(self) -> None:
        valid = {
            "missing": 1,
            "identical": 0,
            "merge": 1,
            "decision": 0,
            "blocked": 0,
        }
        self.assertEqual(
            VERIFY_RELEASE._validated_adoption_summary({"summary": valid}),
            valid,
        )
        malformed = (
            [],
            {},
            {"summary": []},
            {"summary": {key: value for key, value in valid.items() if key != "blocked"}},
            {"summary": dict(valid, unexpected=0)},
            {"summary": dict(valid, missing=True)},
            {"summary": dict(valid, missing=-1)},
        )
        for plan in malformed:
            with self.subTest(plan=plan):
                with self.assertRaisesRegex(
                    VERIFY_RELEASE.VerificationError, "adoption plan"
                ):
                    VERIFY_RELEASE._validated_adoption_summary(plan)

    def test_adoption_summary_does_not_use_local_installer_statuses(self) -> None:
        valid = {
            "missing": 1,
            "identical": 0,
            "merge": 1,
            "decision": 0,
            "blocked": 0,
        }
        with patch.object(
            VERIFY_RELEASE.installer,
            "ADOPTION_STATUSES",
            ("different-verifier-checkout",),
        ):
            self.assertEqual(
                VERIFY_RELEASE._validated_adoption_summary({"summary": valid}),
                valid,
            )

    def test_upgrade_plan_validates_provenance_cardinality_and_null_contracts(self) -> None:
        expected = {"AGENTS.md": b"agents\n", "README.md": b"readme\n"}
        plan = {
            "format": "coding-agent-docs-template/adoption-plan",
            "format_version": 2,
            "stability": "experimental",
            "base_release": {
                "repository": REPOSITORY,
                "version": "2.0.0",
                "source_commit": "b" * 40,
                "locale": "ko",
            },
            "release": {
                "repository": REPOSITORY,
                "version": VERSION,
                "source_commit": SOURCE_COMMIT,
                "locale": "ko",
            },
            "guide": "artifact/docs/template/TEMPLATE_GUIDE.md §2",
            "summary": {
                "missing": 2,
                "identical": 0,
                "merge": 0,
                "decision": 0,
                "blocked": 0,
            },
            "upgrade_summary": {
                "unchanged": 0,
                "template-only": 2,
                "project-only": 0,
                "converged": 1,
                "diverged": 0,
                "blocked": 0,
            },
            "paths": [
                {
                    "path": "AGENTS.md",
                    "policy": "merge",
                    "status": "missing",
                    "upgrade_status": "template-only",
                    "base_sha256": None,
                    "artifact_sha256": VERIFY_RELEASE.installer._sha256(expected["AGENTS.md"]),
                    "target_sha256": None,
                    "target": "absent",
                    "reason": "add it",
                },
                {
                    "path": "OLD.md",
                    "policy": None,
                    "status": None,
                    "upgrade_status": "converged",
                    "base_sha256": VERIFY_RELEASE.installer._sha256(b"old\n"),
                    "artifact_sha256": None,
                    "target_sha256": None,
                    "target": "absent",
                    "reason": (
                        "This path is absent from the current release; review whether "
                        "to keep or remove it by hand."
                    ),
                },
                {
                    "path": "README.md",
                    "policy": "merge",
                    "status": "missing",
                    "upgrade_status": "template-only",
                    "base_sha256": None,
                    "artifact_sha256": VERIFY_RELEASE.installer._sha256(expected["README.md"]),
                    "target_sha256": None,
                    "target": "absent",
                    "reason": "add it",
                },
            ],
        }
        VERIFY_RELEASE._validated_upgrade_plan(
            plan,
            expected_current=expected,
            expected_target={},
            base_members={"OLD.md": b"old\n"},
            repository=REPOSITORY,
            current_version=VERSION,
            base_version="2.0.0",
            current_commit=SOURCE_COMMIT,
            base_commit="b" * 40,
            locale="ko",
        )
        malformed = []
        extra = json.loads(json.dumps(plan))
        extra["unexpected"] = True
        malformed.append(extra)
        wrong_summary = json.loads(json.dumps(plan))
        wrong_summary["summary"]["missing"] = 1
        malformed.append(wrong_summary)
        bad_base_only = json.loads(json.dumps(plan))
        bad_base_only["paths"][1]["policy"] = "merge"
        malformed.append(bad_base_only)
        unhashable_policy = json.loads(json.dumps(plan))
        unhashable_policy["paths"][0]["policy"] = {"merge": True}
        malformed.append(unhashable_policy)
        invented_target = json.loads(json.dumps(plan))
        invented_target["paths"][0].update(
            {
                "status": "merge",
                "upgrade_status": "diverged",
                "target": "file",
                "target_sha256": "d" * 64,
            }
        )
        invented_target["summary"].update({"missing": 1, "merge": 1})
        invented_target["upgrade_summary"].update(
            {"template-only": 1, "diverged": 1}
        )
        malformed.append(invented_target)
        unsorted = json.loads(json.dumps(plan))
        unsorted["paths"].reverse()
        malformed.append(unsorted)
        for candidate in malformed:
            with self.subTest(candidate=candidate):
                with self.assertRaises(VERIFY_RELEASE.VerificationError):
                    VERIFY_RELEASE._validated_upgrade_plan(
                        candidate,
                        expected_current=expected,
                        expected_target={},
                        base_members={"OLD.md": b"old\n"},
                        repository=REPOSITORY,
                        current_version=VERSION,
                        base_version="2.0.0",
                        current_commit=SOURCE_COMMIT,
                        base_commit="b" * 40,
                        locale="ko",
                    )

    def test_upgrade_plan_reads_crlf_and_lf_alike_like_the_installer(self) -> None:
        current = {
            "AGENTS.md": b"one\ntwo\n",
            "NEW.md": b"new\n",
            "README.md": b"readme\n",
            "mixed.md": b"one\ntwo\n",
            "tmixed.md": b"new\n",
        }
        base_members = {
            "AGENTS.md": b"one\r\ntwo\r\n",
            "NEW.md": b"old\n",
            "OLD.md": b"gone\r\n",
            "README.md": b"readme\r\n",
            "mixed.md": b"one\r\ntwo\n",
            "tmixed.md": b"one\r\ntwo\n",
        }
        target = {
            "OLD.md": b"gone\n",
            "README.md": b"readme\r\n",
            "tmixed.md": b"one\ntwo\n",
        }

        def record(members):
            return {"members": [{"path": name, "policy": "merge"} for name in members]}

        def manifest(version, commit):
            return {"repository": REPOSITORY, "version": version, "source_commit": commit}

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, data in target.items():
                (root / name).write_bytes(data)
            plan = VERIFY_RELEASE.installer.upgrade_adoption_plan(
                root,
                manifest(VERSION, SOURCE_COMMIT),
                "ko",
                record(current),
                current,
                manifest("2.0.0", "b" * 40),
                record(base_members),
                base_members,
            )
        self.assertEqual(
            {entry["path"]: entry["upgrade_status"] for entry in plan["paths"]},
            {
                "AGENTS.md": "project-only",
                "NEW.md": "diverged",
                "OLD.md": "template-only",
                "README.md": "unchanged",
                "mixed.md": "project-only",
                "tmixed.md": "template-only",
            },
        )

        def validate(candidate, base=base_members):
            VERIFY_RELEASE._validated_upgrade_plan(
                candidate,
                expected_current=current,
                expected_target=target,
                base_members=base,
                repository=REPOSITORY,
                current_version=VERSION,
                base_version="2.0.0",
                current_commit=SOURCE_COMMIT,
                base_commit="b" * 40,
                locale="ko",
            )

        validate(plan)
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "base hash"):
            validate(plan, dict(base_members, **{"mixed.md": b"one\ntwo\r\n"}))
        # A base hash made up from the current file is not the base release's.
        invented = json.loads(json.dumps(plan))
        invented["paths"][1]["base_sha256"] = VERIFY_RELEASE.installer._sha256(b"new\r\n")
        invented["paths"][1]["upgrade_status"] = "project-only"
        invented["upgrade_summary"].update({"diverged": 0, "project-only": 3})
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "base hash"):
            validate(invented)
        for release in ("base_release", "release"):
            relabelled = json.loads(json.dumps(plan))
            relabelled[release]["source_commit"] = "c" * 40
            with self.subTest(release=release), self.assertRaisesRegex(
                VERIFY_RELEASE.VerificationError, "%s provenance" % release
            ):
                validate(relabelled)
        dropped = json.loads(json.dumps(plan))
        del dropped["paths"][2]
        dropped["upgrade_summary"]["template-only"] -= 1
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "base paths"):
            validate(dropped)
        forged = json.loads(json.dumps(plan))
        forged["paths"][1]["upgrade_status"] = "project-only"
        forged["upgrade_summary"].update({"diverged": 0, "project-only": 3})
        with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "classification"):
            validate(forged)

    def test_remote_names_reject_option_or_url_injection(self) -> None:
        for value in ("--upload-pack=bad", "https://example.test/repo", "bad name"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(VERIFY_RELEASE.VerificationError, "remote"):
                    VERIFY_RELEASE._validated_remote_name(value)

    def test_cli_help_exposes_only_candidate_and_published_verification(self) -> None:
        completed = __import__("subprocess").run(
            [
                sys.executable,
                str(REPOSITORY_ROOT / "scripts/verify-release.py"),
                "--help",
            ],
            stdout=__import__("subprocess").PIPE,
            stderr=__import__("subprocess").PIPE,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("{candidate,published}", completed.stdout)

        published = __import__("subprocess").run(
            [
                sys.executable,
                str(REPOSITORY_ROOT / "scripts/verify-release.py"),
                "published",
                "--help",
            ],
            stdout=__import__("subprocess").PIPE,
            stderr=__import__("subprocess").PIPE,
            text=True,
            encoding="utf-8",
            check=False,
        )
        candidate = __import__("subprocess").run(
            [
                sys.executable,
                str(REPOSITORY_ROOT / "scripts/verify-release.py"),
                "candidate",
                "--help",
            ],
            stdout=__import__("subprocess").PIPE,
            stderr=__import__("subprocess").PIPE,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(published.returncode, 0, published.stderr)
        self.assertEqual(candidate.returncode, 0, candidate.stderr)
        self.assertIn("--base-version", published.stdout)
        self.assertIn("--base-version", candidate.stdout)


if __name__ == "__main__":
    unittest.main()
